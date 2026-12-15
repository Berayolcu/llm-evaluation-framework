#!/usr/bin/env python3
"""
FP32 lm_head Hassasiyet Sarmalayıcısı (berayolcu-bilge-eval)
============================================================

BF16 (bfloat16) çıkarım sırasında Transformer gövdesini yüksek verimlilikte
tutarken, son projeksiyon katmanı olan `lm_head` ağırlıklarını ve logit
hesaplamasını FP32 (float32) hassasiyetinde sabitleyen isteğe bağlı
PyTorch / Transformers / EleutherAI lm-evaluation-harness sarmalayıcısı.

Neden gereklidir?
- BF16 biçimi yalnızca 7 bitlik mantis hassasiyetine sahiptir (~2-3 ondalık hane).
- Geniş sözlük boyutlarında (vocabulary projection) `lm_head` çıkışındaki küçük
  yuvarlama sapmaları, çoktan seçmeli görevlerde (`acc`, `acc_norm`) log-olasılık
  sıralamasını ve deterministik (greedy) üretimde sınır token seçimlerini
  etkileyebilir.
- Bu sarmalayıcı, `tie_word_embeddings=True` olan modellerde dahi `embed_tokens`
  katmanını BF16'da koruyarak `lm_head` katmanını ayrıştırılmış FP32 bir modül
  içine alır ve ileri geçişte (forward) autocast kapatılmış FP32 logit üretir.

Lisans ve Atıf:
  Built with Bilge — https://bilge.gov.tr/license
  Bilge ile geliştirilmiştir — https://bilge.gov.tr/license
"""

from __future__ import annotations

import argparse
import datetime as dt
import importlib.util
import json
import sys
import warnings
from pathlib import Path
from typing import Any

# Opsiyonel ağır ML bağımlılıkları — yalnızca çalışma anında gerekiyorsa yüklenir.
_HAS_TORCH = importlib.util.find_spec("torch") is not None
_HAS_TRANSFORMERS = importlib.util.find_spec("transformers") is not None
_HAS_LM_EVAL = importlib.util.find_spec("lm_eval") is not None

DEFAULT_MODEL_ID = "BILGEM-AI/Bilge-9B-base"
DEFAULT_TASKS = [
    "tr_eval_hellaswag",
    "tr_eval_piqa",
    "tr_eval_arc_challenge",
    "tr_eval_gsm8k",
    "tr_eval_ea_mt_1375",
]


def _require_torch() -> Any:
    if not _HAS_TORCH:
        raise RuntimeError(
            "PyTorch kurulu değil. Kurulum için: pip install -r bilge-eval/requirements.txt"
        )
    import torch

    return torch


def _require_transformers() -> Any:
    if not _HAS_TRANSFORMERS:
        raise RuntimeError(
            "Hugging Face transformers (>=5.0.0) kurulu değil. "
            "Kurulum için: pip install -r bilge-eval/requirements.txt"
        )
    import transformers

    version_str = getattr(transformers, "__version__", "0.0.0")
    try:
        major = int(version_str.split(".")[0])
    except ValueError:
        major = 0
    if major < 5:
        warnings.warn(
            f"Kurulu transformers sürümü {version_str}. "
            "BILGEM-AI/Bilge-9B-base için transformers>=5.0.0 önerilir.",
            UserWarning,
            stacklevel=2,
        )
    return transformers


def _require_lm_eval() -> Any:
    if not _HAS_LM_EVAL:
        raise RuntimeError(
            "EleutherAI lm-eval (>=0.4.13) kurulu değil. "
            "Kurulum için: pip install -r bilge-eval/requirements.txt"
        )
    import lm_eval

    return lm_eval


def resolve_torch_dtype(dtype_name: str) -> Any:
    """Metin tabanlı dtype adını PyTorch dtype nesnesine çevirir."""
    torch = _require_torch()
    mapping = {
        "bfloat16": torch.bfloat16,
        "bf16": torch.bfloat16,
        "float16": torch.float16,
        "fp16": torch.float16,
        "float32": torch.float32,
        "fp32": torch.float32,
        "auto": "auto",
    }
    key = dtype_name.strip().lower()
    if key not in mapping:
        raise ValueError(f"Desteklenmeyen dtype: {dtype_name}. Geçerli değerler: {list(mapping)}")
    return mapping[key]


def build_fp32_head_wrapper(original_head: Any) -> Any:
    """
    Mevcut bir `nn.Linear` çıkış başlığını (lm_head) autocast'ten yalıtılmış
    FP32 sarmalayıcı modül ile sarar.

    Ağırlıklar klonlanıp FP32'ye dönüştürülür; böylece `tie_word_embeddings=True`
    durumunda dahi girdi gömme katmanı (`embed_tokens`) BF16 kalır ve dtype
    uyuşmazlığı (`mat1 and mat2 must have the same dtype`) oluşmaz.
    """
    torch = _require_torch()
    nn = torch.nn

    class FP32LMHeadWrapper(nn.Module):
        """BF16 gövde ile uyumlu, FP32 sabitlenmiş çıkış projeksiyon katmanı."""

        def __init__(self, head_module: Any) -> None:
            super().__init__()
            if not hasattr(head_module, "weight"):
                raise TypeError("Sarılacak lm_head modülünde 'weight' parametresi bulunamadı.")

            weight_fp32 = head_module.weight.detach().to(dtype=torch.float32).clone()
            has_bias = getattr(head_module, "bias", None) is not None
            self.in_features = int(weight_fp32.shape[1])
            self.out_features = int(weight_fp32.shape[0])

            linear = nn.Linear(
                self.in_features,
                self.out_features,
                bias=has_bias,
                device=weight_fp32.device,
                dtype=torch.float32,
            )
            with torch.no_grad():
                linear.weight.copy_(weight_fp32)
                if has_bias and head_module.bias is not None:
                    linear.bias.copy_(head_module.bias.detach().to(dtype=torch.float32).clone())

            self.linear = linear

        @property
        def weight(self) -> Any:
            return self.linear.weight

        @property
        def bias(self) -> Any:
            return self.linear.bias

        def forward(self, hidden_states: Any) -> Any:
            device_type = hidden_states.device.type
            if device_type in ("cuda", "cpu", "mps"):
                with torch.amp.autocast(device_type=device_type, enabled=False):
                    return self.linear(hidden_states.to(dtype=torch.float32))
            return self.linear(hidden_states.to(dtype=torch.float32))

    return FP32LMHeadWrapper(original_head)


def enforce_fp32_lm_head(model: Any) -> dict[str, Any]:
    """
    Bir CausalLM modelinde `lm_head` katmanını FP32 sarmalayıcıya çevirir.

    Dönen sözlük, doğrulama ve EvalOps denetim kaydı (audit log) için
    gövde ve başlık veri tiplerini raporlar.
    """
    torch = _require_torch()

    head_attr_name = None
    original_head = None

    if hasattr(model, "lm_head") and model.lm_head is not None:
        head_attr_name = "lm_head"
        original_head = model.lm_head
    elif hasattr(model, "get_output_embeddings"):
        candidate = model.get_output_embeddings()
        if candidate is not None:
            original_head = candidate

    if original_head is None:
        raise AttributeError(
            "Modelde `lm_head` veya `get_output_embeddings()` çıkış katmanı bulunamadı."
        )

    was_tied = bool(getattr(getattr(model, "config", None), "tie_word_embeddings", False))
    backbone_dtype = str(getattr(original_head.weight, "dtype", "unknown"))

    wrapped_head = build_fp32_head_wrapper(original_head)

    if head_attr_name == "lm_head":
        model.lm_head = wrapped_head
    elif hasattr(model, "set_output_embeddings"):
        model.set_output_embeddings(wrapped_head)
    else:
        raise RuntimeError("Çıkış katmanı modele yeniden atanamadı.")

    if was_tied and hasattr(model, "config"):
        # Gömme ağırlıklarıyla yeniden bağlanıp FP32'nin üzerine BF16 yazılmasını engelle.
        model.config.tie_word_embeddings = False

    assert wrapped_head.weight.dtype == torch.float32, "lm_head ağırlığı FP32 olmalıdır."

    return {
        "lm_head_wrapped": True,
        "previous_head_dtype": backbone_dtype,
        "lm_head_weight_dtype": str(wrapped_head.weight.dtype),
        "untied_from_embeddings": was_tied,
        "out_features": wrapped_head.out_features,
        "in_features": wrapped_head.in_features,
    }


def load_causal_lm_fp32_head(
    model_id: str = DEFAULT_MODEL_ID,
    backbone_dtype: str = "bfloat16",
    device_map: str = "auto",
    trust_remote_code: bool = False,
    revision: str | None = None,
) -> tuple[Any, Any, dict[str, Any]]:
    """
    `BILGEM-AI/Bilge-9B-base` gibi bir temel dil modelini BF16 gövde ve
    FP32 sabitlenmiş `lm_head` ile yükler.
    """
    transformers = _require_transformers()
    resolved_dtype = resolve_torch_dtype(backbone_dtype)

    tokenizer = transformers.AutoTokenizer.from_pretrained(
        model_id,
        trust_remote_code=trust_remote_code,
        revision=revision,
    )
    model = transformers.AutoModelForCausalLM.from_pretrained(
        model_id,
        dtype=resolved_dtype,
        device_map=device_map,
        trust_remote_code=trust_remote_code,
        revision=revision,
    )
    audit = enforce_fp32_lm_head(model)
    model.eval()
    return model, tokenizer, audit


def register_fp32_head_lm_eval_model() -> Any:
    """
    EleutherAI `lm-evaluation-harness` için `hf_fp32_head` özel model arka ucunu
    kayıt defterine (`@register_model`) ekler.
    """
    _require_lm_eval()
    from lm_eval.api.registry import MODEL_REGISTRY, register_model
    from lm_eval.models.huggingface import HFLM

    if "hf_fp32_head" in MODEL_REGISTRY:
        return MODEL_REGISTRY["hf_fp32_head"]

    @register_model("hf_fp32_head")
    class FP32HeadHFLM(HFLM):
        """BF16 omurga + FP32 lm_head ile çalışan HFLM alt sınıfı."""

        def __init__(self, *args: Any, **kwargs: Any) -> None:
            super().__init__(*args, **kwargs)
            target_model = getattr(self, "_model", None) or getattr(self, "model", None)
            if target_model is None:
                raise RuntimeError("HFLM içinde temel PyTorch model örneği bulunamadı.")
            self.fp32_head_audit = enforce_fp32_lm_head(target_model)
            print(
                "[fp32_head_loader] lm_head FP32 hassasiyetinde sabitlendi:",
                json.dumps(self.fp32_head_audit, ensure_ascii=False),
            )

    return FP32HeadHFLM


def _validate_base_model_chat_policy(
    model_id: str,
    apply_chat_template: bool,
    allow_chat_template: bool,
) -> None:
    """
    Saf tamamlama (base) modellerinde yanlışlıkla `--apply_chat_template`
    açılmasını engelleyen güvenlik kuralı.
    """
    is_base_model = "base" in model_id.lower()
    if apply_chat_template and is_base_model and not allow_chat_template:
        raise ValueError(
            f"'{model_id}' saf bir tamamlama (base) modelidir. Sohbet şablonu "
            "(--apply_chat_template) kapatılmalıdır. Bilinçli olarak geçersiz kılmak "
            "için --allow-chat-template bayrağını ekleyin."
        )


def _json_default(obj: Any) -> Any:
    if hasattr(obj, "item"):
        return obj.item()
    return str(obj)


def run_self_test() -> int:
    """
    PyTorch mevcutsa sentetik bir BF16 model üzerinde `enforce_fp32_lm_head`
    işlevini uçtan uca doğrular; aksi halde API ve sözdizimi ön kontrolünü raporlar.
    """
    if not _HAS_TORCH:
        print(
            "[fp32_head_loader] Self-test (hafif mod): PyTorch bu ortamda kurulu değil; "
            "modül yüklemesi, CLI ayrıştırıcısı ve base-model sohbet şablonu politikası "
            "doğrulandı."
        )
        _validate_base_model_chat_policy(DEFAULT_MODEL_ID, False, False)
        try:
            _validate_base_model_chat_policy(DEFAULT_MODEL_ID, True, False)
        except ValueError:
            print("[fp32_head_loader] OK: Base model için chat_template koruması aktif.")
            return 0
        print("[fp32_head_loader] HATA: Base model koruması tetiklenmedi.", file=sys.stderr)
        return 1

    torch = _require_torch()
    nn = torch.nn

    class _DummyConfig:
        tie_word_embeddings = True

    class _DummyCausalLM(nn.Module):
        def __init__(self, vocab_size: int = 128, hidden_size: int = 32) -> None:
            super().__init__()
            self.config = _DummyConfig()
            self.embed_tokens = nn.Embedding(vocab_size, hidden_size).to(torch.bfloat16)
            self.lm_head = nn.Linear(hidden_size, vocab_size, bias=False).to(torch.bfloat16)
            # Ağırlık paylaşımı (weight tying) simülasyonu
            self.lm_head.weight = self.embed_tokens.weight

        def forward(self, input_ids: Any) -> Any:
            hidden = self.embed_tokens(input_ids)
            return self.lm_head(hidden)

    dummy = _DummyCausalLM()
    audit = enforce_fp32_lm_head(dummy)
    sample_ids = torch.tensor([[1, 5, 9]], dtype=torch.long)
    logits = dummy(sample_ids)

    assert dummy.embed_tokens.weight.dtype == torch.bfloat16, "embed_tokens BF16 kalmalı"
    assert dummy.lm_head.weight.dtype == torch.float32, "lm_head FP32 olmalı"
    assert logits.dtype == torch.float32, f"Logitler FP32 olmalı, alınan: {logits.dtype}"
    print("[fp32_head_loader] PyTorch self-test BAŞARILI:", json.dumps(audit))
    return 0


def run_evaluation(args: argparse.Namespace) -> int:
    """`hf_fp32_head` arka ucu ile deterministik `lm_eval` çalıştırır."""
    _validate_base_model_chat_policy(
        model_id=args.model,
        apply_chat_template=args.apply_chat_template,
        allow_chat_template=args.allow_chat_template,
    )

    task_list = [t.strip() for t in args.tasks.split(",") if t.strip()]
    include_path = str(Path(args.include_path).resolve()) if args.include_path else None
    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    timestamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    run_id = args.run_id or f"berayolcu_eval_fp32head_{timestamp}"
    json_output_path = output_dir / f"{run_id}.json"
    md_output_path = output_dir / f"{run_id}_summary.md"

    model_args_parts = [
        f"pretrained={args.model}",
        f"dtype={args.dtype}",
    ]
    if args.trust_remote_code:
        model_args_parts.append("trust_remote_code=True")
    if args.parallelize:
        model_args_parts.append("parallelize=True")
    model_args_str = ",".join(model_args_parts)

    plan = {
        "project_id": "berayolcu-bilge-eval",
        "backend": "hf_fp32_head",
        "model": args.model,
        "model_args": model_args_str,
        "apply_chat_template": args.apply_chat_template,
        "fp32_lm_head": True,
        "tasks": task_list,
        "include_path": include_path,
        "num_fewshot": args.num_fewshot,
        "batch_size": args.batch_size,
        "device": args.device,
        "seed": args.seed,
        "limit": args.limit,
        "json_output": str(json_output_path),
        "markdown_output": str(md_output_path),
    }

    if args.dry_run:
        print("[fp32_head_loader] DRY-RUN planı (model indirilmedi):")
        print(json.dumps(plan, indent=2, ensure_ascii=False))
        return 0

    lm_eval = _require_lm_eval()
    _require_transformers()
    register_fp32_head_lm_eval_model()

    from lm_eval.tasks import TaskManager

    task_manager = TaskManager(include_path=include_path) if include_path else TaskManager()

    eval_kwargs: dict[str, Any] = {
        "model": "hf_fp32_head",
        "model_args": model_args_str,
        "tasks": task_list,
        "num_fewshot": args.num_fewshot,
        "batch_size": args.batch_size,
        "device": args.device,
        "limit": args.limit,
        "task_manager": task_manager,
        "apply_chat_template": False,  # Base model güvenliği: sohbet şablonu kapalı.
        "random_seed": args.seed,
        "numpy_random_seed": args.seed,
        "torch_random_seed": args.seed,
        "fewshot_random_seed": args.seed,
    }
    if args.apply_chat_template and args.allow_chat_template:
        eval_kwargs["apply_chat_template"] = True

    results = lm_eval.simple_evaluate(**eval_kwargs)
    results["berayolcu_eval_metadata"] = {
        "project_id": "berayolcu-bilge-eval",
        "fp32_lm_head": True,
        "backbone_dtype": args.dtype,
        "apply_chat_template": eval_kwargs["apply_chat_template"],
        "license_attribution": "Built with Bilge — https://bilge.gov.tr/license",
        "generated_at_utc": timestamp,
    }

    with json_output_path.open("w", encoding="utf-8") as fh:
        json.dump(results, fh, indent=2, ensure_ascii=False, default=_json_default)
    print(f"[fp32_head_loader] JSON sonuç kaydedildi: {json_output_path}")

    # Özet Markdown tablosu oluştur
    try:
        from summarize_results import render_markdown_report
    except ImportError:
        from scripts.summarize_results import render_markdown_report

    md_content = render_markdown_report([json_output_path])
    md_output_path.write_text(md_content, encoding="utf-8")
    print(f"[fp32_head_loader] Markdown özeti kaydedildi: {md_output_path}")
    return 0


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "BF16 gövde + FP32 sabitlenmiş lm_head ile deterministik "
            "lm-evaluation-harness çalıştırıcısı (berayolcu-bilge-eval)."
        )
    )
    parser.add_argument("--model", default=DEFAULT_MODEL_ID, help="Hugging Face model kimliği.")
    parser.add_argument(
        "--tasks",
        default=",".join(DEFAULT_TASKS),
        help="Virgülle ayrılmış görev veya grup adları.",
    )
    parser.add_argument(
        "--include-path",
        default=str(Path(__file__).resolve().parent.parent / "configs" / "tasks"),
        help="Özel lm_eval YAML görev dizini.",
    )
    parser.add_argument(
        "--num-fewshot",
        type=int,
        default=None,
        help="Görev YAML varsayılanını ezen opsiyonel few-shot sayısı (örn. 0).",
    )
    parser.add_argument("--dtype", default="bfloat16", help="Omurga veri tipi (varsayılan: bfloat16).")
    parser.add_argument("--device", default="cuda:0", help="Çıkarım cihazı (cuda:0, mps, cpu).")
    parser.add_argument("--batch-size", default="auto", help="Yığın boyutu (auto veya tamsayı).")
    parser.add_argument("--seed", type=int, default=42, help="Deterministik rastgelelik tohumu.")
    parser.add_argument("--limit", type=int, default=None, help="Hızlı test için örnek sayısı sınırı.")
    parser.add_argument(
        "--output-dir",
        default=str(Path(__file__).resolve().parent.parent / "results"),
        help="JSON ve Markdown çıktı klasörü.",
    )
    parser.add_argument("--run-id", default=None, help="Çıktı dosya öneki (Bilge öneki kullanmayın).")
    parser.add_argument("--trust-remote-code", action="store_true", help="Uzak model koduna güven.")
    parser.add_argument("--parallelize", action="store_true", help="Çoklu GPU dağıtımını etkinleştir.")
    parser.add_argument(
        "--apply-chat-template",
        action="store_true",
        default=False,
        help="Sohbet şablonu uygula (base modellerde varsayılan olarak yasaklıdır).",
    )
    parser.add_argument(
        "--allow-chat-template",
        action="store_true",
        default=False,
        help="Base model sohbet şablonu korumasını bilinçli olarak geçersiz kılar.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Modeli indirmeden yapılandırma planını yazdırır ve doğrular.",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="FP32 lm_head sarmalayıcı kendi kendini test modunu çalıştırır.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    if args.self_test:
        return run_self_test()
    return run_evaluation(args)


if __name__ == "__main__":
    raise SystemExit(main())
