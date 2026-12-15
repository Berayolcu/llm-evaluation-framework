#!/usr/bin/env bash
# ==============================================================================
# berayolcu-bilge-eval — BILGEM-AI/Bilge-9B-base Değerlendirme Çalıştırıcısı
# ==============================================================================
# Built with Bilge — https://bilge.gov.tr/license
# Bilge ile geliştirilmiştir — https://bilge.gov.tr/license
#
# ÖNEMLİ: BILGEM-AI/Bilge-9B-base saf bir tamamlama (base) modelidir.
# Bu betik kasıtlı olarak `--apply_chat_template` bayrağını KULLANMAZ.
# Varsayılan olarak BF16 gövde + FP32 sabitlenmiş `lm_head` sarmalayıcısı
# (`scripts/fp32_head_loader.py`) üzerinden çalışır; `--no-fp32-head` ile
# standart EleutherAI `lm_eval --model hf` komutuna geçilebilir.
# ==============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
MODULE_DIR="$(cd "${SCRIPT_DIR}/.." && pwd)"

MODEL_ID="${MODEL_ID:-BILGEM-AI/Bilge-9B-base}"
DTYPE="${DTYPE:-bfloat16}"
DEVICE="${DEVICE:-cuda:0}"
BATCH_SIZE="${BATCH_SIZE:-auto}"
SEED="${SEED:-42}"
PROFILE="${PROFILE:-official_repro}"
CUSTOM_TASKS=""
NUM_FEWSHOT=""
LIMIT=""
USE_FP32_HEAD=1
DRY_RUN=0
TRUST_REMOTE_CODE=0
PARALLELIZE=0
OUTPUT_DIR="${OUTPUT_DIR:-${MODULE_DIR}/results}"
INCLUDE_PATH="${MODULE_DIR}/configs/tasks"
RUN_ID=""

usage() {
  cat <<'EOF'
Kullanım:
  ./scripts/run_bilge_9b_eval.sh [seçenekler]

Seçenekler:
  --model <hf_id>            Değerlendirilecek model (varsayılan: BILGEM-AI/Bilge-9B-base)
  --profile <ad>             Görev profili: official_repro | zero_shot | ecosystem
                             (varsayılan: official_repro)
  --tasks <t1,t2,...>        Profil yerine özel virgüllü görev listesi
  --num-fewshot <N>          Tüm görevler için few-shot sayısını sabitle (örn. 0)
  --dtype <tip>              Omurga veri tipi (varsayılan: bfloat16)
  --device <cihaz>           cuda:0 | mps | cpu (varsayılan: cuda:0)
  --batch-size <değer>       auto veya tamsayı (varsayılan: auto)
  --seed <N>                 Deterministik tohum (varsayılan: 42)
  --limit <N>                Hızlı duman testi için örnek sayısı üst sınırı
  --fp32-head                BF16 gövde + FP32 lm_head sarmalayıcısını kullan (varsayılan)
  --no-fp32-head             Standart lm_eval (--model hf) arka ucunu kullan
  --parallelize              Çoklu GPU dağıtımını etkinleştir
  --trust-remote-code        Uzak model koduna güven
  --output-dir <dizin>       JSON ve Markdown çıktı klasörü (varsayılan: results/)
  --run-id <kimlik>          Özel koşum dosya öneki (Bilge öneki kullanmayın)
  --dry-run                  Model indirmeden çalıştırılacak komutu doğrula ve yazdır
  -h, --help                 Bu yardım mesajını göster
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --model) MODEL_ID="$2"; shift 2 ;;
    --profile) PROFILE="$2"; shift 2 ;;
    --tasks) CUSTOM_TASKS="$2"; shift 2 ;;
    --num-fewshot) NUM_FEWSHOT="$2"; shift 2 ;;
    --dtype) DTYPE="$2"; shift 2 ;;
    --device) DEVICE="$2"; shift 2 ;;
    --batch-size) BATCH_SIZE="$2"; shift 2 ;;
    --seed) SEED="$2"; shift 2 ;;
    --limit) LIMIT="$2"; shift 2 ;;
    --fp32-head) USE_FP32_HEAD=1; shift ;;
    --no-fp32-head) USE_FP32_HEAD=0; shift ;;
    --parallelize) PARALLELIZE=1; shift ;;
    --trust-remote-code) TRUST_REMOTE_CODE=1; shift ;;
    --output-dir) OUTPUT_DIR="$2"; shift 2 ;;
    --run-id) RUN_ID="$2"; shift 2 ;;
    --dry-run) DRY_RUN=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *)
      echo "[HATA] Bilinmeyen seçenek: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

# Profil -> görev eşlemesi
if [[ -n "${CUSTOM_TASKS}" ]]; then
  TASKS="${CUSTOM_TASKS}"
else
  case "${PROFILE}" in
    official_repro)
      TASKS="tr_eval_hellaswag,tr_eval_piqa,tr_eval_arc_challenge,tr_eval_gsm8k,tr_eval_ea_mt_1375"
      ;;
    zero_shot)
      TASKS="tr_eval_hellaswag,tr_eval_piqa,tr_eval_arc_challenge,tr_eval_gsm8k,tr_eval_ea_mt_1375"
      NUM_FEWSHOT="0"
      ;;
    ecosystem)
      TASKS="tr_eval_tr_mmlu,tr_eval_cetvel,tr_eval_mukayese,tr_eval_turblimp"
      ;;
    *)
      echo "[HATA] Geçersiz profil: ${PROFILE}. Seçenekler: official_repro | zero_shot | ecosystem" >&2
      exit 1
      ;;
  esac
fi

if [[ ! -d "${INCLUDE_PATH}" ]]; then
  echo "[HATA] Görev yapılandırma dizini bulunamadı: ${INCLUDE_PATH}" >&2
  exit 1
fi

mkdir -p "${OUTPUT_DIR}"

TIMESTAMP="$(date -u +%Y%m%dT%H%M%SZ)"
if [[ -z "${RUN_ID}" ]]; then
  MODE_TAG="fp32head"
  if [[ "${USE_FP32_HEAD}" -eq 0 ]]; then
    MODE_TAG="stdhf"
  fi
  RUN_ID="berayolcu_eval_${PROFILE}_${MODE_TAG}_${TIMESTAMP}"
fi

# Bilge Topluluk Lisansı 1.0 marka politikası kontrolü: çıktı dosya adı "Bilge" ile başlayamaz
if [[ "${RUN_ID}" =~ ^[Bb][Ii][Ll][Gg][Ee] ]]; then
  echo "[HATA] Bilge Topluluk Lisansı 1.0 gereği çıktı dosya/model adları 'Bilge' önekiyle başlayamaz: ${RUN_ID}" >&2
  exit 1
fi

echo "=============================================================================="
echo " berayolcu-bilge-eval | Deterministik Base Model Değerlendirme Koşumu"
echo "=============================================================================="
echo " Model             : ${MODEL_ID}"
echo " Chat Template     : KAPALI (base completion modeli — --apply_chat_template YOK)"
echo " Gövde Hassasiyeti : ${DTYPE}"
echo " FP32 lm_head      : $( [[ "${USE_FP32_HEAD}" -eq 1 ]] && echo 'ETKİN' || echo 'KAPALI (standart lm_eval)' )"
echo " Profil / Görevler : ${PROFILE} -> ${TASKS}"
echo " Few-Shot Override : ${NUM_FEWSHOT:-<YAML varsayılanı>}"
echo " Seed              : ${SEED}"
echo " Cihaz / Batch     : ${DEVICE} / ${BATCH_SIZE}"
echo " Çıktı Dizini      : ${OUTPUT_DIR}"
echo "=============================================================================="

if [[ "${USE_FP32_HEAD}" -eq 1 ]]; then
  CMD=(
    python3 "${SCRIPT_DIR}/fp32_head_loader.py"
    --model "${MODEL_ID}"
    --tasks "${TASKS}"
    --include-path "${INCLUDE_PATH}"
    --dtype "${DTYPE}"
    --device "${DEVICE}"
    --batch-size "${BATCH_SIZE}"
    --seed "${SEED}"
    --output-dir "${OUTPUT_DIR}"
    --run-id "${RUN_ID}"
  )
  [[ -n "${NUM_FEWSHOT}" ]] && CMD+=(--num-fewshot "${NUM_FEWSHOT}")
  [[ -n "${LIMIT}" ]] && CMD+=(--limit "${LIMIT}")
  [[ "${TRUST_REMOTE_CODE}" -eq 1 ]] && CMD+=(--trust-remote-code)
  [[ "${PARALLELIZE}" -eq 1 ]] && CMD+=(--parallelize)
  [[ "${DRY_RUN}" -eq 1 ]] && CMD+=(--dry-run)

  "${CMD[@]}"
else
  MODEL_ARGS="pretrained=${MODEL_ID},dtype=${DTYPE}"
  [[ "${TRUST_REMOTE_CODE}" -eq 1 ]] && MODEL_ARGS="${MODEL_ARGS},trust_remote_code=True"
  [[ "${PARALLELIZE}" -eq 1 ]] && MODEL_ARGS="${MODEL_ARGS},parallelize=True"

  JSON_OUT="${OUTPUT_DIR}/${RUN_ID}.json"
  MD_OUT="${OUTPUT_DIR}/${RUN_ID}_summary.md"

  # NOT: Bilge-9B-base saf tamamlama modeli olduğundan --apply_chat_template BİLİNÇLİ OLARAK EKLENMEMİŞTİR.
  CMD=(
    lm_eval
    --model hf
    --model_args "${MODEL_ARGS}"
    --tasks "${TASKS}"
    --include_path "${INCLUDE_PATH}"
    --device "${DEVICE}"
    --batch_size "${BATCH_SIZE}"
    --seed "${SEED},${SEED},${SEED},${SEED}"
    --output_path "${JSON_OUT}"
  )
  [[ -n "${NUM_FEWSHOT}" ]] && CMD+=(--num_fewshot "${NUM_FEWSHOT}")
  [[ -n "${LIMIT}" ]] && CMD+=(--limit "${LIMIT}")

  if [[ "${DRY_RUN}" -eq 1 ]]; then
    echo "[DRY-RUN] Çalıştırılacak komut:"
    printf '  %q' "${CMD[@]}"
    echo ""
    exit 0
  fi

  "${CMD[@]}"

  # lm_eval çıktı dosyasını veya klasörünü Markdown özet tablosuna dönüştür
  python3 "${SCRIPT_DIR}/summarize_results.py" \
    --inputs "${OUTPUT_DIR}" \
    --output "${MD_OUT}"
fi
