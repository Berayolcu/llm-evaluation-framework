# LLM Evaluation Framework Notes

Bu repository, Büyük Dil Modellerinin değerlendirme boyutlarını sistematik olarak inceleyen bir çalışmadır.

## İçerik

- Yapay Zekanın Evrimi
- LLM Temelleri
- Evaluation Parametreleri
- Senaryo Bazlı Analizler
- Trade-off Tartışmaları

> Evaluation tek bir skor değildir.
> Çok amaçlı bir optimizasyon problemidir.

---

## Uygulamalı EvalOps Modülü: `bilge-eval/`

Bu depodaki kavramsal değerlendirme çerçevesini somut, modüler ve tekrarlanabilir bir değerlendirme boru hattına dönüştürmek amacıyla TÜBİTAK BİLGEM tarafından yayımlanan açık ağırlıklı **BİLGE** dil modeli ailesi için [`bilge-eval/`](bilge-eval/README.md) modülü eklenmiştir.

### Modülün Temel Bileşenleri

- **Tekrarlanabilir `lm-evaluation-harness` Görevleri (`configs/`):** `BILGEM-AI/Bilge-9B-base` saf tamamlama modeli için sohbet şablonu (`--apply_chat_template`) olmadan, deterministik tohumlarla (`seed: 42`) resmî `BILGEM-AI/*` setlerinin (`Hellaswag-TR`, `PIQA-TR`, `ARC-Challenge-TR`, `GSM8K-TR`, `EA-MT-Benchmark-1375`) yeniden üretimi ve Türkçe ekosistem benchmark şablonları (`TR-MMLU`, `CETVEL`, `Mukayese`, `TurBLiMP`).
- **BF16 Gövde + FP32 `lm_head` Hassasiyet Sarmalayıcısı (`scripts/fp32_head_loader.py`):** BF16 çıkarım sırasında `lm_head` çıkış projeksiyonunda oluşabilecek sayısal yuvarlama sapmalarını engellemek amacıyla `lm_head` ağırlıklarını ve logit hesaplamasını FP32'de sabitleyen isteğe bağlı PyTorch / Transformers / `lm-eval` sarmalayıcısı.
- **Türkçe Olumsuzluk ve Mevzuat Odaklı Embedding Değerlendirme Hattı (`evals/embedding_negation_tr.py`):** MacBook Air M1 (MPS/CPU) ve düşük VRAM ortamlarında `BILGEM-AI/Bilge-embedding-1B` modelini Türkçenin sondan eklemeli yapısına, olumsuzluk eklerine (`-ma/-me`, `-sız/-siz`), edilgen çatıya ve finans/mevzuat istisnalarına duyarlı 30 zorlayıcı çift üzerinde (`Recall@1`, `Recall@3`, `MRR`, negatif çift ayrım marjı) test eden boru hattı (`--dry-run` destekli).

Kurulum adımları, donanım gereksinimleri ve zero-shot / few-shot / `acc_norm` parametre analizleri için ayrıntılı dokümantasyona bakınız: **[bilge-eval/README.md](bilge-eval/README.md)**

> **Built with Bilge — https://bilge.gov.tr/license**  
> **Bilge ile geliştirilmiştir — https://bilge.gov.tr/license**
