#!/usr/bin/env python3
"""
Türkçe Olumsuzluk, Edilgen Çatı ve Mevzuat Gömme Değerlendiricisi
==================================================================

`BILGEM-AI/Bilge-embedding-1B` modelini MacBook Air M1 (Apple Silicon MPS),
CPU veya düşük VRAM'li GPU ortamlarında doğrudan çalıştırarak Türkçenin
sondan eklemeli yapısına, olumsuzluk eklerine (`-ma/-me`, `-sız/-siz`),
edilgen çatıya ve finans/mevzuat istisnalarına duyarlılığını ölçer.

Hesaplanan Metrikler (Cosine Similarity üzerinden):
  - Recall@1  : Doğru (pozitif) pasajın tüm korpus içinde 1. sırada getirilme oranı
  - Recall@3  : Doğru (pozitif) pasajın ilk 3 içinde yer alma oranı
  - MRR       : Ortalama Ters Sıralama (Mean Reciprocal Rank)
  - Negatif Çift Ayrım Marjı: cos(q, d_pos) - cos(q, d_hard_neg) ortalama, medyan,
    min, maks, standart sapma ve ikili kazanma oranı (pairwise win rate)
  - Hard-Negative Karıştırma Oranı: Zorlayıcı negatifin 1. sırayı alması oranı

Kullanım Örnekleri:
  # Model indirmeden boru hattını sahte vektörlerle uçtan uca test etme:
  python3 bilge-eval/evals/embedding_negation_tr.py --dry-run

  # MacBook Air M1 (MPS) veya CPU üzerinde canlı değerlendirme:
  python3 bilge-eval/evals/embedding_negation_tr.py --device auto --batch-size 8

Lisans ve Atıf:
  Built with Bilge — https://bilge.gov.tr/license
  Bilge ile geliştirilmiştir — https://bilge.gov.tr/license
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import importlib.util
import json
import math
import random
import statistics
import sys
from pathlib import Path
from typing import Any

DEFAULT_MODEL_ID = "BILGEM-AI/Bilge-embedding-1B"
# BILGEM-AI/Bilge-embedding-1B model kartında önerilen asimetrik sorgu yönergesi
DEFAULT_QUERY_PROMPT = (
    "Yönerge: Bir soru verildiğinde, soruyu yanıtlayan pasajları getirin\nSorgu: "
)
DRY_RUN_EMBEDDING_DIM = 2048

_HAS_NUMPY = importlib.util.find_spec("numpy") is not None
_HAS_TORCH = importlib.util.find_spec("torch") is not None
_HAS_SENTENCE_TRANSFORMERS = importlib.util.find_spec("sentence_transformers") is not None


def load_negation_dataset(dataset_path: Path) -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """Gömülü Türkçe olumsuzluk ve mevzuat test setini yükler ve şemasını doğrular."""
    if not dataset_path.exists():
        raise FileNotFoundError(f"Test veri seti bulunamadı: {dataset_path}")

    raw = json.loads(dataset_path.read_text(encoding="utf-8"))
    pairs = raw.get("pairs")
    if not isinstance(pairs, list) or len(pairs) < 25:
        raise ValueError(
            f"Test seti en az 25 zorlayıcı çift içermelidir; bulunan: "
            f"{len(pairs) if isinstance(pairs, list) else 0}"
        )

    required_keys = {"id", "category", "phenomenon", "query", "positive_doc", "hard_negative_doc"}
    seen_ids: set[str] = set()
    for idx, item in enumerate(pairs):
        missing = required_keys - set(item.keys())
        if missing:
            raise ValueError(f"Kayıt #{idx} eksik alanlar içeriyor: {sorted(missing)}")
        pair_id = str(item["id"]).strip()
        if not pair_id or pair_id in seen_ids:
            raise ValueError(f"Geçersiz veya yinelenen çift kimliği: '{pair_id}'")
        seen_ids.add(pair_id)
        for field in ("query", "positive_doc", "hard_negative_doc"):
            if not isinstance(item[field], str) or not item[field].strip():
                raise ValueError(f"'{pair_id}' kaydında '{field}' alanı boş olamaz.")

    return raw.get("metadata", {}), pairs


def detect_best_device(requested: str = "auto") -> str:
    """MacBook Air M1 (MPS), CUDA veya CPU arasında en uygun cihazı seçer."""
    req = requested.strip().lower()
    if req != "auto":
        return req
    if not _HAS_TORCH:
        return "cpu"
    import torch

    if hasattr(torch.backends, "mps") and torch.backends.mps.is_available():
        return "mps"
    if torch.cuda.is_available():
        return "cuda"
    return "cpu"


def _resolve_model_dtype(dtype_name: str, device: str) -> Any:
    import torch

    key = dtype_name.strip().lower()
    if key == "auto":
        # M1 MPS üzerinde fp16 düşük bellek için idealdir; CPU üzerinde fp32 en kararlıdır.
        if device == "mps":
            return torch.float16
        if device.startswith("cuda"):
            return torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16
        return torch.float32

    mapping = {
        "float16": torch.float16,
        "fp16": torch.float16,
        "bfloat16": torch.bfloat16,
        "bf16": torch.bfloat16,
        "float32": torch.float32,
        "fp32": torch.float32,
    }
    if key not in mapping:
        raise ValueError(f"Desteklenmeyen dtype: {dtype_name}")
    return mapping[key]


def _l2_normalize_py(vec: list[float]) -> list[float]:
    norm = math.sqrt(sum(v * v for v in vec))
    if norm == 0.0:
        return vec
    return [v / norm for v in vec]


def _dot_py(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def _stable_unit_vector_py(tag: str, dim: int, seed: int) -> list[float]:
    digest = hashlib.sha256(f"{seed}:{tag}".encode("utf-8")).digest()
    rng = random.Random(int.from_bytes(digest[:8], "big"))
    raw = [rng.gauss(0.0, 1.0) for _ in range(dim)]
    return _l2_normalize_py(raw)


def _generate_dry_run_embeddings(
    pairs: list[dict[str, Any]],
    dim: int = DRY_RUN_EMBEDDING_DIM,
    seed: int = 42,
) -> tuple[list[list[float]], list[list[float]], str]:
    """
    Model indirmeden tüm boru hattını doğrulamak için deterministik,
    L2-normalize edilmiş sentetik vektörler üretir.

    Zorlayıcı negatif doküman, sorguyla yüksek yüzeysel kelime örtüşmesini
    simüle edecek biçimde sorgunun "ortak konu" bileşenini paylaşır; pozitif
    doküman ise ek olarak kutupluluk/anlam bileşenini taşır.
    """
    backend_used = "numpy" if _HAS_NUMPY else "stdlib_math"
    rng = random.Random(seed)

    query_vecs: list[list[float]] = []
    corpus_vecs: list[list[float]] = []

    if _HAS_NUMPY:
        import numpy as np

        np_rng = np.random.default_rng(seed)

        def _unit_np() -> Any:
            v = np_rng.standard_normal(dim, dtype=np.float32)
            return v / (np.linalg.norm(v) + 1e-12)

        for item in pairs:
            topic = _unit_np()
            polarity = _unit_np()
            q_noise = _unit_np()
            pos_noise = _unit_np()
            neg_noise = _unit_np()

            # Çiftlerin küçük bir kısmında zorlayıcı negatifin öne geçtiği gerçekçi sapma simülasyonu
            polarity_strength = float(np_rng.uniform(0.08, 0.42))
            hard_flip = rng.random() < 0.12

            q_vec = 0.78 * topic + 0.48 * polarity + 0.16 * q_noise
            if hard_flip:
                pos_vec = 0.72 * topic + 0.12 * polarity + 0.45 * pos_noise
                neg_vec = 0.76 * topic + 0.24 * polarity + 0.30 * neg_noise
            else:
                pos_vec = 0.72 * topic + (0.35 + polarity_strength) * polarity + 0.28 * pos_noise
                neg_vec = 0.76 * topic - 0.10 * polarity + 0.36 * neg_noise

            q_vec = q_vec / (np.linalg.norm(q_vec) + 1e-12)
            pos_vec = pos_vec / (np.linalg.norm(pos_vec) + 1e-12)
            neg_vec = neg_vec / (np.linalg.norm(neg_vec) + 1e-12)

            query_vecs.append(q_vec.tolist())
            corpus_vecs.append(pos_vec.tolist())
            corpus_vecs.append(neg_vec.tolist())

        return query_vecs, corpus_vecs, backend_used

    # NumPy kurulu olmayan temiz Python ortamlarında yüksek hız için kompakt sentetik boyut
    effective_dim = min(dim, 256)
    for item in pairs:
        pid = item["id"]
        topic = _stable_unit_vector_py(f"{pid}:topic", effective_dim, seed)
        polarity = _stable_unit_vector_py(f"{pid}:polarity", effective_dim, seed)
        q_noise = _stable_unit_vector_py(f"{pid}:qn", effective_dim, seed)
        pos_noise = _stable_unit_vector_py(f"{pid}:pn", effective_dim, seed)
        neg_noise = _stable_unit_vector_py(f"{pid}:nn", effective_dim, seed)

        polarity_strength = rng.uniform(0.08, 0.42)
        hard_flip = rng.random() < 0.12

        q_vec = _l2_normalize_py(
            [0.78 * t + 0.48 * p + 0.16 * n for t, p, n in zip(topic, polarity, q_noise)]
        )
        if hard_flip:
            pos_vec = _l2_normalize_py(
                [0.72 * t + 0.12 * p + 0.45 * n for t, p, n in zip(topic, polarity, pos_noise)]
            )
            neg_vec = _l2_normalize_py(
                [0.76 * t + 0.24 * p + 0.30 * n for t, p, n in zip(topic, polarity, neg_noise)]
            )
        else:
            pos_vec = _l2_normalize_py(
                [
                    0.72 * t + (0.35 + polarity_strength) * p + 0.28 * n
                    for t, p, n in zip(topic, polarity, pos_noise)
                ]
            )
            neg_vec = _l2_normalize_py(
                [0.76 * t - 0.10 * p + 0.36 * n for t, p, n in zip(topic, polarity, neg_noise)]
            )

        query_vecs.append(q_vec)
        corpus_vecs.append(pos_vec)
        corpus_vecs.append(neg_vec)

    return query_vecs, corpus_vecs, backend_used


def _encode_with_bilge_embedding(
    pairs: list[dict[str, Any]],
    model_id: str,
    device: str,
    dtype_name: str,
    batch_size: int,
    query_prompt: str,
    max_seq_length: int | None,
) -> tuple[list[list[float]], list[list[float]], dict[str, Any]]:
    """
    `BILGEM-AI/Bilge-embedding-1B` modelini MacBook Air M1 (MPS), CPU veya düşük
    VRAM ortamına uygun biçimde yükleyip sorgu ve pasaj gömmelerini hesaplar.
    """
    if not _HAS_SENTENCE_TRANSFORMERS or not _HAS_TORCH:
        raise RuntimeError(
            "Canlı model değerlendirmesi için `torch` ve `sentence-transformers` gerekir. "
            "Kurulum: pip install -r bilge-eval/requirements.txt "
            "(veya boru hattı testi için `--dry-run` bayrağını kullanın)."
        )

    import torch
    from sentence_transformers import SentenceTransformer

    torch_dtype = _resolve_model_dtype(dtype_name, device)
    model_kwargs: dict[str, Any] = {"dtype": torch_dtype}

    model = SentenceTransformer(
        model_id,
        device=device,
        trust_remote_code=True,
        model_kwargs=model_kwargs,
    )
    if max_seq_length is not None:
        model.max_seq_length = max_seq_length

    queries = [f"{query_prompt}{item['query']}" for item in pairs]
    corpus_docs: list[str] = []
    for item in pairs:
        corpus_docs.append(item["positive_doc"])
        corpus_docs.append(item["hard_negative_doc"])

    with torch.inference_mode():
        q_embs = model.encode(
            queries,
            batch_size=batch_size,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=True,
        )
        d_embs = model.encode(
            corpus_docs,
            batch_size=batch_size,
            normalize_embeddings=True,
            convert_to_numpy=True,
            show_progress_bar=True,
        )

    runtime_info = {
        "torch_version": torch.__version__,
        "resolved_device": device,
        "resolved_dtype": str(torch_dtype),
        "embedding_dim": int(q_embs.shape[1]),
        "max_seq_length": int(getattr(model, "max_seq_length", 0)),
        "batch_size": batch_size,
        "query_prompt_applied": bool(query_prompt),
    }
    return q_embs.astype("float32").tolist(), d_embs.astype("float32").tolist(), runtime_info


def compute_cosine_matrix(
    query_vecs: list[list[float]],
    corpus_vecs: list[list[float]],
) -> list[list[float]]:
    """L2-normalize edilmiş vektörler arasında (N_q x N_d) cosine similarity matrisi hesaplar."""
    if _HAS_NUMPY:
        import numpy as np

        q_mat = np.asarray(query_vecs, dtype=np.float32)
        d_mat = np.asarray(corpus_vecs, dtype=np.float32)
        q_norms = np.linalg.norm(q_mat, axis=1, keepdims=True) + 1e-12
        d_norms = np.linalg.norm(d_mat, axis=1, keepdims=True) + 1e-12
        sim = (q_mat / q_norms) @ (d_mat / d_norms).T
        return sim.tolist()

    q_normed = [_l2_normalize_py(v) for v in query_vecs]
    d_normed = [_l2_normalize_py(v) for v in corpus_vecs]
    return [[_dot_py(qv, dv) for dv in d_normed] for qv in q_normed]


def evaluate_retrieval_metrics(
    pairs: list[dict[str, Any]],
    sim_matrix: list[list[float]],
) -> dict[str, Any]:
    """
    Tüm 2N dokümanlık ortak korpus üzerinden Recall@1, Recall@3, MRR ve
    pozitif / zorlayıcı negatif ayrım marjını hesaplar.

    Korpus düzeni:
      - Çift i için pozitif doküman indeksi        : 2 * i
      - Çift i için zorlayıcı negatif indeks      : 2 * i + 1
    """
    n_queries = len(pairs)
    recall_at_1_hits = 0
    recall_at_3_hits = 0
    reciprocal_ranks: list[float] = []
    pos_sims: list[float] = []
    hard_neg_sims: list[float] = []
    margins: list[float] = []
    pairwise_wins = 0
    hard_neg_top1_confusions = 0

    per_query_records: list[dict[str, Any]] = []
    by_category: dict[str, list[dict[str, Any]]] = {}

    for idx, item in enumerate(pairs):
        scores = sim_matrix[idx]
        pos_idx = 2 * idx
        neg_idx = 2 * idx + 1

        ranked_indices = sorted(range(len(scores)), key=lambda j: scores[j], reverse=True)
        pos_rank = ranked_indices.index(pos_idx) + 1
        neg_rank = ranked_indices.index(neg_idx) + 1
        top1_idx = ranked_indices[0]

        pos_sim = float(scores[pos_idx])
        neg_sim = float(scores[neg_idx])
        margin = pos_sim - neg_sim

        hit_1 = pos_rank == 1
        hit_3 = pos_rank <= 3
        rr = 1.0 / pos_rank
        pair_win = pos_sim > neg_sim
        neg_confused_top1 = top1_idx == neg_idx

        recall_at_1_hits += int(hit_1)
        recall_at_3_hits += int(hit_3)
        reciprocal_ranks.append(rr)
        pos_sims.append(pos_sim)
        hard_neg_sims.append(neg_sim)
        margins.append(margin)
        pairwise_wins += int(pair_win)
        hard_neg_top1_confusions += int(neg_confused_top1)

        record = {
            "id": item["id"],
            "category": item["category"],
            "phenomenon": item["phenomenon"],
            "query": item["query"],
            "positive_similarity": round(pos_sim, 6),
            "hard_negative_similarity": round(neg_sim, 6),
            "negation_margin": round(margin, 6),
            "positive_rank": pos_rank,
            "hard_negative_rank": neg_rank,
            "recall_at_1": hit_1,
            "recall_at_3": hit_3,
            "reciprocal_rank": round(rr, 6),
            "pairwise_win": pair_win,
            "hard_negative_ranked_first": neg_confused_top1,
        }
        per_query_records.append(record)
        by_category.setdefault(item["category"], []).append(record)

    category_summary: dict[str, dict[str, Any]] = {}
    for cat, recs in sorted(by_category.items()):
        c_n = len(recs)
        c_margins = [r["negation_margin"] for r in recs]
        category_summary[cat] = {
            "count": c_n,
            "recall_at_1": round(sum(int(r["recall_at_1"]) for r in recs) / c_n, 4),
            "recall_at_3": round(sum(int(r["recall_at_3"]) for r in recs) / c_n, 4),
            "mrr": round(sum(r["reciprocal_rank"] for r in recs) / c_n, 4),
            "mean_margin": round(statistics.mean(c_margins), 4),
            "pairwise_win_rate": round(sum(int(r["pairwise_win"]) for r in recs) / c_n, 4),
        }

    hardest_pairs = sorted(per_query_records, key=lambda r: r["negation_margin"])[:5]

    overall = {
        "num_queries": n_queries,
        "corpus_size": n_queries * 2,
        "recall_at_1": round(recall_at_1_hits / n_queries, 4),
        "recall_at_3": round(recall_at_3_hits / n_queries, 4),
        "mrr": round(statistics.mean(reciprocal_ranks), 4),
        "positive_similarity_mean": round(statistics.mean(pos_sims), 4),
        "hard_negative_similarity_mean": round(statistics.mean(hard_neg_sims), 4),
        "negative_pair_margin_mean": round(statistics.mean(margins), 4),
        "negative_pair_margin_median": round(statistics.median(margins), 4),
        "negative_pair_margin_std": round(statistics.pstdev(margins), 4),
        "negative_pair_margin_min": round(min(margins), 4),
        "negative_pair_margin_max": round(max(margins), 4),
        "pairwise_win_rate": round(pairwise_wins / n_queries, 4),
        "hard_negative_top1_confusion_rate": round(hard_neg_top1_confusions / n_queries, 4),
    }

    return {
        "overall": overall,
        "by_category": category_summary,
        "hardest_pairs": hardest_pairs,
        "per_query": per_query_records,
    }


def print_console_report(report: dict[str, Any]) -> None:
    """Konsola okunabilir Türkçe EvalOps gömme raporu basar."""
    meta = report["evaluation_metadata"]
    ov = report["metrics"]["overall"]

    print("=" * 82)
    print(" berayolcu-bilge-eval | Türkçe Olumsuzluk & Mevzuat Embedding Değerlendirmesi")
    print("=" * 82)
    if meta["mode"] == "dry_run_synthetic":
        print(" [DRY-RUN UYARISI] Sahte sentetik vektörler kullanıldı; skorlar yalnızca")
        print(" boru hattı doğrulaması içindir, gerçek Bilge-embedding-1B skoru değildir.")
        print("-" * 82)
    print(f" Model          : {meta['model_id']}")
    print(f" Çalışma Modu   : {meta['mode']} (cihaz: {meta['device']})")
    print(f" Sorgu / Korpus : {ov['num_queries']} sorgu / {ov['corpus_size']} pasaj")
    print(f" Veri Seti      : {meta['dataset_path']}")
    print("-" * 82)
    print(f" Recall@1                     : {ov['recall_at_1'] * 100:6.2f}%")
    print(f" Recall@3                     : {ov['recall_at_3'] * 100:6.2f}%")
    print(f" MRR                          : {ov['mrr']:6.4f}")
    print(f" Ort. Pozitif Cosine Sim      : {ov['positive_similarity_mean']:+.4f}")
    print(f" Ort. Zorlayıcı Negatif Sim   : {ov['hard_negative_similarity_mean']:+.4f}")
    print(
        f" Negatif Çift Ayrım Marjı     : {ov['negative_pair_margin_mean']:+.4f} "
        f"(medyan: {ov['negative_pair_margin_median']:+.4f}, "
        f"min: {ov['negative_pair_margin_min']:+.4f}, "
        f"maks: {ov['negative_pair_margin_max']:+.4f})"
    )
    print(f" İkili Kazanma Oranı (Pos>Neg): {ov['pairwise_win_rate'] * 100:6.2f}%")
    print(f" Hard-Neg Top-1 Karıştırma    : {ov['hard_negative_top1_confusion_rate'] * 100:6.2f}%")
    print("-" * 82)
    print(" Kategori Bazlı Kırılım:")
    print(f" {'Kategori':<32} {'N':>3} {'R@1':>8} {'R@3':>8} {'MRR':>8} {'Marj':>9}")
    for cat, stats in report["metrics"]["by_category"].items():
        print(
            f" {cat:<32} {stats['count']:>3} "
            f"{stats['recall_at_1'] * 100:>7.1f}% "
            f"{stats['recall_at_3'] * 100:>7.1f}% "
            f"{stats['mrr']:>8.4f} "
            f"{stats['mean_margin']:>+9.4f}"
        )
    print("-" * 82)
    print(" En Düşük Ayrım Marjına Sahip 5 Çift (Hata Analizi):")
    for row in report["metrics"]["hardest_pairs"]:
        print(
            f" - {row['id']} [{row['category']}] | "
            f"marj={row['negation_margin']:+.4f} "
            f"(pos={row['positive_similarity']:+.4f}, neg={row['hard_negative_similarity']:+.4f}, "
            f"pos_rank={row['positive_rank']})"
        )
    print("=" * 82)
    print(f" Rapor kaydedildi: {meta['output_path']}")
    print(" Atıf: Built with Bilge — https://bilge.gov.tr/license")
    print("=" * 82)


def build_arg_parser() -> argparse.ArgumentParser:
    module_dir = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description=(
            "BILGEM-AI/Bilge-embedding-1B için Türkçe olumsuzluk, edilgen çatı ve "
            "finans/mevzuat duyarlılığı değerlendirme betiği."
        )
    )
    parser.add_argument(
        "--model",
        default=DEFAULT_MODEL_ID,
        help=f"Hugging Face embedding model kimliği (varsayılan: {DEFAULT_MODEL_ID}).",
    )
    parser.add_argument(
        "--dataset",
        default=str(module_dir / "data" / "tr_negation_retrieval.json"),
        help="Türkçe olumsuzluk test seti JSON yolu.",
    )
    parser.add_argument(
        "--output",
        default=str(module_dir / "results" / "embedding_eval_report.json"),
        help="Çıktı JSON rapor yolu.",
    )
    parser.add_argument(
        "--device",
        default="auto",
        help="Çıkarım cihazı: auto | mps | cpu | cuda (varsayılan: auto).",
    )
    parser.add_argument(
        "--dtype",
        default="auto",
        help="Model ağırlık veri tipi: auto | float16 | bfloat16 | float32.",
    )
    parser.add_argument(
        "--batch-size",
        type=int,
        default=8,
        help="MacBook Air M1 / düşük VRAM için güvenli yığın boyutu (varsayılan: 8).",
    )
    parser.add_argument(
        "--max-seq-length",
        type=int,
        default=512,
        help="Maksimum dizi uzunluğu (düşük bellek tüketimi için varsayılan: 512).",
    )
    parser.add_argument(
        "--query-prompt",
        default=DEFAULT_QUERY_PROMPT,
        help="Asimetrik getirme (retrieval) için sorgu öneki.",
    )
    parser.add_argument(
        "--no-query-prompt",
        action="store_true",
        help="Ablasyon testi için sorgu yönerge önekini devre dışı bırakır.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Dry-run sahte vektör üretimi için deterministik tohum.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Model indirmeden deterministik sahte vektörlerle uçtan uca boru hattı testi yapar.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    dataset_path = Path(args.dataset).resolve()
    output_path = Path(args.output).resolve()
    output_path.parent.mkdir(parents=True, exist_ok=True)

    dataset_meta, pairs = load_negation_dataset(dataset_path)
    effective_prompt = "" if args.no_query_prompt else args.query_prompt

    if args.dry_run:
        resolved_device = "synthetic_cpu"
        query_vecs, corpus_vecs, math_backend = _generate_dry_run_embeddings(
            pairs=pairs,
            dim=DRY_RUN_EMBEDDING_DIM,
            seed=args.seed,
        )
        runtime_info: dict[str, Any] = {
            "math_backend": math_backend,
            "embedding_dim": len(query_vecs[0]),
            "seed": args.seed,
            "query_prompt_applied": bool(effective_prompt),
            "note": "Sentetik vektörler yalnızca boru hattı doğrulaması içindir.",
        }
        mode = "dry_run_synthetic"
    else:
        resolved_device = detect_best_device(args.device)
        query_vecs, corpus_vecs, runtime_info = _encode_with_bilge_embedding(
            pairs=pairs,
            model_id=args.model,
            device=resolved_device,
            dtype_name=args.dtype,
            batch_size=args.batch_size,
            query_prompt=effective_prompt,
            max_seq_length=args.max_seq_length,
        )
        mode = "live_model_inference"

    sim_matrix = compute_cosine_matrix(query_vecs, corpus_vecs)
    metrics = evaluate_retrieval_metrics(pairs, sim_matrix)

    report = {
        "evaluation_metadata": {
            "project_id": "berayolcu-bilge-eval",
            "generated_at_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "mode": mode,
            "model_id": args.model,
            "device": resolved_device,
            "dataset_id": dataset_meta.get("dataset_id", dataset_path.name),
            "dataset_path": str(dataset_path),
            "output_path": str(output_path),
            "runtime": runtime_info,
            "license_compliance": {
                "license_spdx": "bilge-community-1.0",
                "attribution_en": "Built with Bilge — https://bilge.gov.tr/license",
                "attribution_tr": "Bilge ile geliştirilmiştir — https://bilge.gov.tr/license",
            },
        },
        "metrics": metrics,
    }

    output_path.write_text(
        json.dumps(report, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print_console_report(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
