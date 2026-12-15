#!/usr/bin/env python3
"""
lm-evaluation-harness JSON Sonuçlarını Markdown Tablosuna Dönüştürücü
=====================================================================

`results/` klasöründeki bir veya daha fazla `lm_eval` JSON çıktı dosyasını okur,
`acc`, `acc_norm`, `exact_match`, `bleu`, `chrf` metriklerini ve `acc_norm - acc`
farkını özetleyen tekrarlanabilir bir Markdown raporu üretir.

Harici paket bağımlılığı yoktur (yalnızca Python standart kütüphanesi).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
from pathlib import Path
from typing import Any


def _extract_metric(task_metrics: dict[str, Any], candidates: list[str]) -> tuple[float | None, float | None]:
    """`lm_eval` v0.4.x anahtar biçimlerinden (`acc,none` vb.) metrik ve stderr çıkarır."""
    for base in candidates:
        for key, value in task_metrics.items():
            if not isinstance(value, (int, float)):
                continue
            if key == base or key.startswith(f"{base},"):
                stderr_key = key.replace(base, f"{base}_stderr", 1)
                stderr_val = task_metrics.get(stderr_key)
                stderr_num = float(stderr_val) if isinstance(stderr_val, (int, float)) else None
                return float(value), stderr_num
    return None, None


def _fmt_score(val: float | None, stderr: float | None = None, as_percent: bool = True) -> str:
    if val is None:
        return "—"
    if as_percent and val <= 1.0:
        score_str = f"{val * 100:.2f}%"
        if stderr is not None and stderr <= 1.0:
            score_str += f" (±{stderr * 100:.2f})"
        return score_str
    score_str = f"{val:.2f}"
    if stderr is not None:
        score_str += f" (±{stderr:.2f})"
    return score_str


def parse_lm_eval_json(json_path: Path) -> dict[str, Any]:
    """Tek bir lm-evaluation-harness JSON raporunu standart sözlüğe dönüştürür."""
    payload = json.loads(json_path.read_text(encoding="utf-8"))
    results = payload.get("results", {})
    n_shot = payload.get("n-shot", {})
    config = payload.get("config", {})
    custom_meta = payload.get("berayolcu_eval_metadata", {})

    rows: list[dict[str, Any]] = []
    for task_name, metrics in sorted(results.items()):
        if not isinstance(metrics, dict):
            continue
        acc, acc_se = _extract_metric(metrics, ["acc"])
        acc_norm, acc_norm_se = _extract_metric(metrics, ["acc_norm"])
        em, em_se = _extract_metric(metrics, ["exact_match"])
        bleu, bleu_se = _extract_metric(metrics, ["bleu"])
        chrf, chrf_se = _extract_metric(metrics, ["chrf"])

        norm_delta = None
        if acc is not None and acc_norm is not None:
            norm_delta = (acc_norm - acc) * 100.0

        rows.append(
            {
                "task": task_name,
                "fewshot": n_shot.get(task_name, "—"),
                "acc": acc,
                "acc_se": acc_se,
                "acc_norm": acc_norm,
                "acc_norm_se": acc_norm_se,
                "norm_delta_pp": norm_delta,
                "exact_match": em,
                "exact_match_se": em_se,
                "bleu": bleu,
                "bleu_se": bleu_se,
                "chrf": chrf,
                "chrf_se": chrf_se,
            }
        )

    return {
        "source_file": json_path.name,
        "model": config.get("model_args", custom_meta.get("model", "bilinmiyor")),
        "backend": config.get("model", custom_meta.get("backend", "hf")),
        "fp32_lm_head": custom_meta.get("fp32_lm_head", False),
        "apply_chat_template": custom_meta.get("apply_chat_template", False),
        "rows": rows,
    }


def render_markdown_report(json_paths: list[Path]) -> str:
    """Birden fazla JSON sonucunu birleştirilmiş Markdown özet tablosuna çevirir."""
    now_utc = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [
        "# EvalOps Değerlendirme Özet Raporu (`berayolcu-bilge-eval`)",
        "",
        f"- **Oluşturulma Zamanı:** {now_utc}",
        "- **Lisans Atfı:** Built with Bilge — https://bilge.gov.tr/license",
        "- **Türkçe Atıf:** Bilge ile geliştirilmiştir — https://bilge.gov.tr/license",
        "",
    ]

    for path in json_paths:
        parsed = parse_lm_eval_json(path)
        lines.extend(
            [
                f"## Koşum: `{parsed['source_file']}`",
                "",
                f"- **Arka Uç (`backend`):** `{parsed['backend']}`",
                f"- **Model Argümanları:** `{parsed['model']}`",
                f"- **FP32 `lm_head`:** `{parsed['fp32_lm_head']}`",
                f"- **Chat Template:** `{parsed['apply_chat_template']}`",
                "",
                "| Görev | Few-Shot | `acc` | `acc_norm` | `acc_norm - acc` (puan) | `exact_match` | `BLEU` | `chrF` |",
                "|---|---:|---:|---:|---:|---:|---:|---:|",
            ]
        )
        if not parsed["rows"]:
            lines.append("| *(Sonuç satırı bulunamadı)* | — | — | — | — | — | — | — |")
        else:
            for row in parsed["rows"]:
                delta_str = (
                    f"{row['norm_delta_pp']:+.2f}"
                    if row["norm_delta_pp"] is not None
                    else "—"
                )
                lines.append(
                    "| `{task}` | {fewshot} | {acc} | {acc_norm} | {delta} | {em} | {bleu} | {chrf} |".format(
                        task=row["task"],
                        fewshot=row["fewshot"],
                        acc=_fmt_score(row["acc"], row["acc_se"], as_percent=True),
                        acc_norm=_fmt_score(row["acc_norm"], row["acc_norm_se"], as_percent=True),
                        delta=delta_str,
                        em=_fmt_score(row["exact_match"], row["exact_match_se"], as_percent=True),
                        bleu=_fmt_score(row["bleu"], row["bleu_se"], as_percent=False),
                        chrf=_fmt_score(row["chrf"], row["chrf_se"], as_percent=False),
                    )
                )
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="lm-evaluation-harness JSON çıktılarını Markdown özet tablosuna dönüştürür."
    )
    parser.add_argument(
        "--inputs",
        nargs="+",
        required=True,
        help="Girdi JSON dosyaları veya JSON dosyalarını içeren klasör yolları.",
    )
    parser.add_argument(
        "--output",
        default=str(Path(__file__).resolve().parent.parent / "results" / "eval_summary.md"),
        help="Çıktı Markdown dosya yolu.",
    )
    args = parser.parse_args(argv)

    json_files: list[Path] = []
    for raw in args.inputs:
        p = Path(raw)
        if p.is_dir():
            json_files.extend(sorted(p.rglob("*.json")))
        elif p.is_file():
            json_files.append(p)

    # Yalnızca lm_eval sonuç şemasına ("results" anahtarı) sahip dosyaları dahil et
    valid_lm_eval_files: list[Path] = []
    for candidate in json_files:
        if candidate.name == "embedding_eval_report.json":
            continue
        try:
            data = json.loads(candidate.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if isinstance(data, dict) and isinstance(data.get("results"), dict):
            valid_lm_eval_files.append(candidate)

    json_files = valid_lm_eval_files

    if not json_files:
        print("[summarize_results] İşlenecek lm_eval JSON dosyası bulunamadı.")
        return 1

    report = render_markdown_report(json_files)
    output_path = Path(args.output)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding="utf-8")
    print(f"[summarize_results] Özet Markdown yazıldı: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
