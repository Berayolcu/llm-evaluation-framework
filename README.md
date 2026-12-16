# LLM Evaluation Framework

Bu depo, **tek bir modele veya sağlayıcıya bağlı kalmaksızın** Büyük Dil Modellerinin (LLM) çok boyutlu değerlendirme mimarisini, **Stanford HELM** (Holistic Evaluation of Language Models) yaklaşımını, **EvalOps** parametrelerini ve **Türkçe dil yapısı** özelindeki değerlendirme metodolojisini genel bir mühendislik çerçevesinde ele alır.

> Evaluation tek bir skor değildir.  
> Çok amaçlı bir optimizasyon problemidir.

---

## Temel Odak Alanları

- **Modelden Bağımsız Çok Boyutlu Değerlendirme:** Doğruluk (`Truthfulness`), fayda (`Helpfulness`), güvenlik (`Safety`), adalet (`Bias`), açıklık (`Clarity`), tutarlılık (`Consistency`), verimlilik (`Efficiency`) ve sağlamlık (`Robustness`) eksenlerinde bütüncül ölçüm.
- **Stanford HELM Yaklaşımı:** Tekil liderlik tablosu skorları yerine senaryo–metrik matrisi üzerinden şeffaf, tekrarlanabilir ve karşılaştırılabilir değerlendirme tasarımı.
- **Parametreler Arası Trade-Off Analizi:** Güvenlik–yardımseverlik, verimlilik–açıklık, bağlam uzunluğu–maliyet ve doğruluk–gecikme arasındaki çok amaçlı optimizasyon dengeleri.
- **Türkçe Özelinde Değerlendirme Metodolojisi:** Sondan eklemeli morfoloji, tokenizasyon parçalanması, olumsuzluk ekleri (`-ma/-me`, `-sız/-siz`), edilgen çatı, uzunluk-normalize metrikler (`acc_norm`) ve Türkçe kıyaslama setleri.

---

## Yazı Dizisi Yol Haritası (`medium-articles/`)

[`medium-articles/`](medium-articles/) klasörü altında ilerleyen genel LLM Değerlendirme ve EvalOps yazı dizisi, teoriden uygulamaya uzanan ana omurgayı oluşturur:

| Bölüm | Başlık / Kapsam | Odak Boyutları | Durum |
| :---: | :--- | :--- | :---: |
| **01** | [Sembolik Yapay Zekâdan Büyük Dil Modellerine: Evrim, Mimari ve Değerlendirme Bilinci](medium-articles/01-ai-evolution.md) | Tarihsel evrim, Attention, Türkçe tokenizasyon, değerlendirme bilinci | ✅ Yayımlandı |
| **02** | [Yapay Zekanın Vicdanı: LLM Değerlendirme Parametreleri ve EvalOps](medium-articles/02-llm-evaluation-parameters-and-evalops.md) | 8 temel parametre, trade-off dengesi, yaşayan pratik olarak EvalOps | ✅ Yayımlandı |
| **03** | [Tek Bir Skorun Ötesinde: Stanford HELM, Akıl Yürütme Senaryoları ve Değerlendirme Pratiği](medium-articles/03-stanford-helm-reasoning-and-evaluation-practice.md) | Stanford HELM ilkeleri, akıl yürütme senaryoları, kalibrasyon, uygulamalı puanlama ve hibrit EvalOps | ✅ Yayımlandı |
| **04** | [Gerçeklik ile Fayda Arasındaki İnce Çizgi: Truthfulness, Helpfulness ve Halüsinasyon Anatomisi](medium-articles/04-truthfulness-helpfulness-and-hallucination-anatomy.md) | `Truthfulness`, `Helpfulness`, halüsinasyon türleri, dalkavukluk (`sycophancy`), doğrulama hiyerarşisi ve kısıtlama trade-off'ları | ✅ Yayımlandı |
| **05** | [Kırmızı Çizgiler ve Görünmeyen Aynalar: Safety, Bias ve Stanford HELM Perspektifi](medium-articles/05-safety-bias-and-stanford-helm-perspective.md) | `Safety`, `Bias`, `Fairness`, `Toxicity`, over-refusal, counterfactual flipping ve adversarial stres testleri | ✅ Yayımlandı |
| **06** | [Görünmez Arayüz ve Mantıksal Omurga: Clarity, Consistency ve Stanford HELM Perspektifi](medium-articles/06-clarity-consistency-and-stanford-helm-perspective.md) | `Clarity`, `Consistency`, `Coherence`, `Invariance`, akıcılık yanılsaması ve çok kısıtlı stres testleri | ✅ Yayımlandı |
| **07** | [Sinyal, Gürültü ve Kırılmazlık: Efficiency, Robustness ve Stanford HELM Perspektifi](medium-articles/07-efficiency-robustness-and-stanford-helm-perspective.md) | `Efficiency`, `Robustness`, sinyal/gürültü, verbosity bias, pertürbasyon değişmezliği ve çelişki tespiti | ✅ Yayımlandı |
| **08** | [Kusursuz Model Yoktur, Dengeli Sistem Vardır: Parametre Çakışmaları (Trade-off), Senaryo Tasarımı ve Stanford HELM](medium-articles/08-parameter-trade-offs-scenario-design-and-stanford-helm.md) | 7 parametre çakışması, Pareto sınırı, 12 değerlendirme senaryosu, Senaryo × Metrik matrisi ve negatif kısıtlama stres testleri | ✅ Yayımlandı |
| **09** | [Sayılar Yalan Söylemez, Akıl Yürütme Çöker: Aritmetik Değerlendirme ve Stanford HELM Perspektifi](medium-articles/09-arithmetic-quantitative-reasoning-and-stanford-helm.md) | Aritmetik ve sayısal akıl yürütme, 3 adımlı çözüm zinciri, `GSM8K`, `MATH`, `Chain-of-Thought` ve tuzak testleri | ✅ Yayımlandı |
| **10** | [Bilgi Değil, Geçerlilik: Mantıksal Akıl Yürütme, Çıkarım Zinciri ve Stanford HELM Perspektifi](medium-articles/10-logical-deductive-reasoning-and-stanford-helm.md) | Mantıksal geçerlilik, 3 adımlı çıkarım zinciri, `Synthetic Reasoning`, `Dyck`, `bAbI`, `LSAT` ve paradoks testleri | ✅ Yayımlandı |
| **11** | [Katı Kurallar ve Yazılmamış Gerçekler: Instruction Following, Commonsense Reasoning ve Stanford HELM](medium-articles/11-instruction-following-commonsense-reasoning-and-stanford-helm.md) | `INSTRUCT` kısıt ve format sadakati, `COMMON` dünya modelleme, `HELM Instruct`, `HellaSwag`, `OpenBookQA` ve kültürel kalibrasyon | ✅ Yayımlandı |
| **12** | [Satır Arasını Okumak ve Doğru Sesi Bulmak: Reading Comprehension, Language & Communication ve Stanford HELM](medium-articles/12-reading-comprehension-language-communication-and-stanford-helm.md) | `READING` metne sadakat, `LANG` üslup ve hedef kitle adaptasyonu, `NarrativeQA`, `QuAC`, `XSUM` ve `HELM Instruct` | ✅ Yayımlandı |
| **13** | [Hayal Gücünün Sınırı ve Belleğin Sadakati: Creative Transformation, Memory & Retrieval ve Stanford HELM](medium-articles/13-creative-transformation-memory-retrieval-and-stanford-helm.md) | `CREATIVE` özgünlük–anlam sadakati, `MEMORY` bağlam sürekliliği, `MS MARCO`, `QuAC` ve *Lost in the Middle* | ✅ Yayımlandı |

---

## Depo Yapısı

```text
llm-evaluation-framework/
├── README.md            # Genel değerlendirme mimarisi ve yazı dizisi yol haritası
├── medium-articles/     # Genel LLM değerlendirme & EvalOps yazı dizisi ve görselleri
└── bilge-eval/          # İlk uygulamalı vaka çalışması (TÜBİTAK BİLGEM BİLGE ailesi)
```

---

## Uygulamalı Vaka Çalışması (Case Study #1): [`bilge-eval/`](bilge-eval/README.md)

Bu depoda geliştirilen modelden bağımsız EvalOps metodolojisinin ulusal, açık ağırlıklı **TÜBİTAK BİLGEM BİLGE** dil modeli ailesi üzerindeki ilk uygulamalı vaka çalışmasıdır. Modül; `lm-evaluation-harness` tabanlı deterministik Türkçe kıyaslama yapılandırmalarını, BF16 gövdede FP32 `lm_head` hassasiyet sarmalayıcısını ve Türkçe olumsuzluk/mevzuat duyarlılığına odaklanan embedding değerlendirme hattını içerir.

Kurulum, donanım gereksinimleri ve çalıştırma adımları için: **[bilge-eval/README.md](bilge-eval/README.md)**

> *Not (`bilge-eval/` vaka çalışması lisans atfı):* **Built with Bilge — https://bilge.gov.tr/license** · **Bilge ile geliştirilmiştir — https://bilge.gov.tr/license**
