# `berayolcu-bilge-eval` (`bilge-eval/`) — Türkçe LLM & Embedding EvalOps Modülü

> **Built with Bilge — https://bilge.gov.tr/license**  
> **Bilge ile geliştirilmiştir — https://bilge.gov.tr/license**

Bu modül, `llm-evaluation-framework` deposundaki teorik EvalOps ilkelerini (doğruluk, tutarlılık, sağlamlık, verimlilik ve Türkçe sondan eklemeli morfoloji farkındalığı) TÜBİTAK BİLGEM tarafından yayımlanan açık ağırlıklı **BİLGE** dil modeli ailesi için **modüler, deterministik ve tekrarlanabilir** bir değerlendirme boru hattına dönüştürür.

---

## 1. Lisans ve Marka Uyumu (`Bilge Topluluk Lisansı 1.0`)

- **Lisans Kimliği:** `bilge-community-1.0` ([https://bilge.gov.tr/license](https://bilge.gov.tr/license))
- **Zorunlu Atıflar:**
  - `Built with Bilge — https://bilge.gov.tr/license`
  - `Bilge ile geliştirilmiştir — https://bilge.gov.tr/license`
- **İsimlendirme Politikası:** `Bilge Topluluk Lisansı 1.0` marka kuralları doğrultusunda bu modül altında oluşturulan hiçbir paket, çıktı modeli, görev kimliği veya rapor dosyası `"Bilge"` / `"Bilge-"` marka ön ekiyle başlamaz (`berayolcu-bilge-eval` proje kimliği, `tr_eval_*` görev adları ve `berayolcu_eval_*` çıktı önekleri kullanılır).
- **Bağımsızlık Beyanı:** Bu proje bağımsız bir topluluk EvalOps modülüdür; TÜBİTAK veya TÜBİTAK BİLGEM tarafından resmî olarak onaylandığı, test edildiği veya doğrulandığı beyan edilmez.

---

## 2. Klasör ve Dosya Mimarisi

```text
bilge-eval/
├── README.md                                 # Dokümantasyon, donanım ve metrik rehberi
├── requirements.txt                          # Sabitlenmiş minimum bağımlılıklar
├── configs/
│   ├── bilge_9b_tr_benchmarks.yaml           # Tek doğruluk kaynağı: deterministik benchmark manifestosu
│   └── tasks/                                # lm-evaluation-harness --include_path görev/grup YAML'ları
│       ├── berayolcu_tr_official_suite.yaml  # Resmî BILGEM-AI benchmark grubu
│       ├── berayolcu_tr_ecosystem_suite.yaml # Ekosistem benchmark grubu
│       ├── tr_eval_hellaswag.yaml            # BILGEM-AI/Hellaswag-TR
│       ├── tr_eval_piqa.yaml                 # BILGEM-AI/PIQA-TR
│       ├── tr_eval_arc_challenge.yaml        # BILGEM-AI/ARC-Challenge-TR
│       ├── tr_eval_gsm8k.yaml                # BILGEM-AI/GSM8K-TR
│       ├── tr_eval_ea_mt_1375.yaml           # BILGEM-AI/EA-MT-Benchmark-1375
│       ├── tr_eval_tr_mmlu.yaml              # TR-MMLU entegrasyon şablonu
│       ├── tr_eval_cetvel.yaml               # CETVEL entegrasyon şablonu
│       ├── tr_eval_mukayese.yaml             # Mukayese entegrasyon şablonu
│       └── tr_eval_turblimp.yaml             # TurBLiMP minimal çiftler şablonu
├── scripts/
│   ├── run_bilge_9b_eval.sh                  # Base-model güvenli (chat_template kapalı) çalıştırıcı
│   ├── fp32_head_loader.py                   # BF16 gövde + FP32 lm_head PyTorch/lm_eval sarmalayıcısı
│   └── summarize_results.py                  # lm_eval JSON -> Markdown özet tablo dönüştürücüsü
├── evals/
│   └── embedding_negation_tr.py              # Bilge-embedding-1B olumsuzluk & mevzuat değerlendiricisi
├── data/
│   └── tr_negation_retrieval.json            # 30 zorlayıcı Türkçe pozitif/negatif sorgu-doküman çifti
└── results/
    └── embedding_eval_report.json            # Çalıştırma çıktıları (JSON + Markdown tabloları)
```

---

## 3. Kurulum ve Erişim Adımları

### 3.1. Sanal Ortam ve Bağımlılıklar

```bash
cd llm-evaluation-framework/bilge-eval
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```

> **Not:** `BILGEM-AI/Bilge-9B-base` için `transformers>=5.0.0`, deterministik özel görev YAML desteği için `lm-eval>=0.4.13` gereklidir.

### 3.2. Hugging Face Lisans Onayı ve Kimlik Doğrulama

`BILGEM-AI/Bilge-9B-base` ve `BILGEM-AI/Bilge-embedding-1B` depoları Hugging Face üzerinde **Bilge Topluluk Lisansı 1.0** onayı gerektirir:

1. Hugging Face hesabınızla oturum açıp model kartlarındaki lisans koşullarını onaylayın:
   - `https://huggingface.co/BILGEM-AI/Bilge-9B-base`
   - `https://huggingface.co/BILGEM-AI/Bilge-embedding-1B`
2. Yerel ortamda oturum açın:
   ```bash
   huggingface-cli login
   ```

---

## 4. Donanım Gereksinimleri (`Bilge-9B-base` vs. `Bilge-embedding-1B`)

| Özellik | `BILGEM-AI/Bilge-9B-base` | `BILGEM-AI/Bilge-embedding-1B` |
|---|---|---|
| **Model Türü** | Saf Tamamlama (Pre-trained Base LLM) | Çift Yönlü Metin Gömme (Bidirectional Embedding) |
| **Parametre / Mimari** | ~9,03 Milyar parametre, 36 katman | ~1,3 Milyar parametre (2048-boyut, mean pooling) |
| **Bağlam Penceresi** | 40.960 token | 512–4096 token (düşük bellekte `512` önerilir) |
| **Ağırlık Belleği (BF16 / FP16)** | ~18,1 GB | ~2,6 GB |
| **Ağırlık Belleği (FP32)** | ~36,1 GB | ~5,2 GB |
| **Önerilen Minimum Donanım** | **24 GB VRAM** GPU (RTX 4090, L4, A10G, A100) + 32 GB sistem RAM | **MacBook Air M1 (8–16 GB Unified Memory, MPS)** veya **8 GB RAM CPU** / **4 GB+ VRAM GPU** |
| **FP32 `lm_head` Ek Maliyeti** | Yalnızca çıkış katmanı için ~1–2 GB ek VRAM (omurga BF16 kalır) | Geçerli değil (L2 normalizasyon `fp32` yapılır) |
| **Düşük Bellek Notu** | Çoklu GPU için `--parallelize`; tek GPU'da `--batch-size auto` | Varsayılan `--batch-size 8` ve `--max-seq-length 512` ile M1 Air üzerinde doğrudan çalışır |

---

## 5. Değerlendirme Metodolojisi: Zero-Shot, Few-Shot, `acc_norm` ve FP32 `lm_head`

EvalOps açısından aynı modelde yalnızca birkaç yapılandırma parametresinin değişmesi kıyaslama skorlarını **5 ila 20+ puan** değiştirebilir. Bu modül tüm parametreleri açık ve deterministik biçimde sabitler:

### 5.1. Base Modelde `--apply_chat_template` Neden Kullanılmaz?

`BILGEM-AI/Bilge-9B-base` talimat-ayarlı (instruct/chat) bir model değil, saf bir **metin tamamlama (next-token prediction)** temel modelidir.
- Sohbet şablonu (`--apply_chat_template`) eklemek, modelin ön-eğitim dağılımında bulunmayan rol belirteçlerini (system/user/assistant etiketleri) bağlama enjekte ederek **log-olasılık kalibrasyonunu bozar** ve üretim görevlerinde sonlanmama/halüsinasyon üretir.
- Hem `scripts/run_bilge_9b_eval.sh` hem de `scripts/fp32_head_loader.py` sohbet şablonunu varsayılan olarak kapatır ve base model kimliği algılandığında yanlışlıkla etkinleştirilmesini engeller.

### 5.2. Zero-Shot vs. Few-Shot Parametre Farkının Skorlara Etkisi

- **Zero-Shot (`num_fewshot: 0`):** Modelin yalnızca ham bilgi dağılımını ve sezgisel tamamlama eğilimini ölçer. Özellikle çok adımlı matematik (`GSM8K-TR`) veya yapılandırılmış çeviri (`EA-MT-Benchmark-1375`) görevlerinde taban modeller beklenen çıktı biçimini (`#### <sayı>` vb.) bilmediği için gerçek akıl yürütme kapasitesinin altında skor üretebilir.
- **Few-Shot (`num_fewshot: 3, 5, 10, 25`):** Bağlam-içi öğrenme (in-context learning) yoluyla taban modele yalnızca beklenen çıktı biçimini ve görev kalıbını öğretir. Resmî kıyaslamaları yeniden üretirken her görevde bire bir aynı `num_fewshot` ve aynı `fewshot_random_seed` (`42`) değerini kullanmak zorunludur.
- Bu modülde `--profile official_repro` (standart few-shot) ile `--profile zero_shot` (0-shot tanılama) profilleri arasında tek komutla ablasyon yapılabilir.

### 5.3. `acc` ile `acc_norm` Farkı ve Türkçe Sondan Eklemeli Yapıya Etkisi

Çoktan seçmeli görevlerde (`Hellaswag-TR`, `PIQA-TR`, `ARC-Challenge-TR`) EleutherAI `lm-evaluation-harness` iki farklı doğruluk metriği hesaplar:

- **Ham Doğruluk (`acc`):** Aday seçenek $c$ için toplam koşullu log-olasılığı maksimize eder:
  $$\text{skor}_{\text{raw}}(c) = \sum_{t=1}^{|c|} \log P(c_t \mid x, c_{<t})$$
  Her ek token negatif bir log-olasılık ($\log P \le 0$) eklediği için **daha uzun seçenekler sistematik olarak cezalandırılır**.
- **Uzunluk-Normalize Doğruluk (`acc_norm`):** Log-olasılık toplamını adayın karakter/bayt uzunluğuna bölerek uzunluk yanlılığını giderir:
  $$\text{skor}_{\text{norm}}(c) = \frac{\sum_{t=1}^{|c|} \log P(c_t \mid x, c_{<t})}{\text{len}(c)}$$

**Türkçe için neden kritik?** Türkçe sondan eklemeli (agglutinative) bir dildir; çekim ve yapım ekleri doğru seçeneğin kelime/alt-kelime (subword) sayısını çeldiriciye göre belirgin biçimde artırabilir. Bu nedenle ham `acc` kısa seçeneklere haksız avantaj sağlarken, **`acc_norm` gerçek anlamsal tercihi daha adil yansıtır**. `scripts/summarize_results.py` her iki metriği ve `acc_norm - acc` puan farkını yan yana raporlar.

### 5.4. BF16 Çıkarımında FP32 `lm_head` Sabitlemesi (`scripts/fp32_head_loader.py`)

BF16 (`bfloat16`) yalnızca 7 bitlik mantis taşıdığı için geniş sözlük projeksiyonunda (`hidden_size -> vocab_size`) son `lm_head` matris çarpımında küçük yuvarlama sapmaları birikebilir. `scripts/fp32_head_loader.py`:
- Transformer gövdesini ve `embed_tokens` katmanını bellek verimli **BF16**'da tutar.
- `lm_head` ağırlıklarını ayrıştırılmış (untied) bir **FP32** modüle kopyalar ve `forward` sırasında `autocast` kapalı biçimde gizli durumları `float32` olarak projekte eder.
- Böylece hem `RuntimeError: mat1 and mat2 must have the same dtype` hatası önlenir hem de `loglikelihood` / `acc_norm` skorları sayısal olarak kararlı hale gelir.

---

## 6. Kullanım Rehberi

### 6.1. `BILGEM-AI/Bilge-9B-base` Değerlendirme Çalıştırıcısı

```bash
# 1) Model indirmeden yapılandırmayı ve komut planını doğrula (dry-run)
./scripts/run_bilge_9b_eval.sh --dry-run

# 2) Resmî setlerin (Hellaswag-TR, PIQA-TR, ARC-Challenge-TR, GSM8K-TR, EA-MT-1375)
#    BF16 gövde + FP32 lm_head ile deterministik yeniden üretimi
./scripts/run_bilge_9b_eval.sh --profile official_repro --fp32-head --device cuda:0

# 3) Zero-shot vs Few-shot karşılaştırması için 0-shot koşumu
./scripts/run_bilge_9b_eval.sh --profile zero_shot --fp32-head --device cuda:0

# 4) Ekosistem benchmark şablonları (TR-MMLU, CETVEL, Mukayese, TurBLiMP)
./scripts/run_bilge_9b_eval.sh --profile ecosystem --fp32-head --device cuda:0

# 5) Standart EleutherAI lm_eval (--model hf) arka ucuyla karşılaştırma
./scripts/run_bilge_9b_eval.sh --profile official_repro --no-fp32-head --device cuda:0

# 6) Hızlı 20 örneklik duman testi
./scripts/run_bilge_9b_eval.sh --tasks tr_eval_piqa,tr_eval_arc_challenge --limit 20
```

Tüm JSON sonuçları ve otomatik oluşturulan Markdown özet tabloları `results/` klasörüne yazılır. Mevcut JSON dosyalarından özet tabloyu yeniden üretmek için:

```bash
python3 scripts/summarize_results.py --inputs results/ --output results/eval_summary.md
```

### 6.2. `BILGEM-AI/Bilge-embedding-1B` Olumsuzluk & Mevzuat Testi

`data/tr_negation_retrieval.json`, 5 zorlayıcı kategoride **30 pozitif/negatif sorgu-doküman çifti** (60 pasajlık ortak getirme korpusu) içerir:
1. `olumsuzluk_fiil_mame`: `-ma/-me`, `-maz/-mez` fiil olumsuzlukları
2. `yokluk_eki_siz_suz`: `-sız/-siz/-suz/-süz` (`teminatsız` vs `teminatlı`, `kefilsiz` vs `kefilli`, `onaysız` vs `onaylı`)
3. `edilgen_cati_ve_ozne_rolu`: Edilgen çatı ve fail/sorumlu rolü değişimleri (`banka tarafından` vs `kart hamili tarafından`)
4. `sondan_eklemeli_morfoloji`: Ek zincirleri ve çift olumsuzluk (`devredilemeyecek`, `reddedilememesi`, `gitmeksizin`, `kapanmamışsa`)
5. `finans_ve_mevzuat_istisnalari`: BDDK, SPK, TCMB, TMSF, MASAK, KKDF/BSMV ve tüketici hukuku istisnaları

```bash
# 1) Model indirmeden sahte vektörlerle uçtan uca boru hattı doğrulaması (--dry-run)
python3 evals/embedding_negation_tr.py --dry-run

# 2) MacBook Air M1 (MPS otomatik algılama) veya CPU üzerinde canlı değerlendirme
python3 evals/embedding_negation_tr.py --device auto --batch-size 8

# 3) Asimetrik sorgu yönergesi olmadan ablasyon testi
python3 evals/embedding_negation_tr.py --device auto --no-query-prompt
```

Çıktı konsolda özet tablo olarak gösterilir ve tam hata analiziyle birlikte `results/embedding_eval_report.json` dosyasına kaydedilir.

---

## 7. Atıf ve Kaynakça

- **Built with Bilge — https://bilge.gov.tr/license**
- **Bilge ile geliştirilmiştir — https://bilge.gov.tr/license**
- TÜBİTAK BİLGEM Hugging Face Organizasyonu: `https://huggingface.co/BILGEM-AI`
- EleutherAI `lm-evaluation-harness`: `https://github.com/EleutherAI/lm-evaluation-harness`
