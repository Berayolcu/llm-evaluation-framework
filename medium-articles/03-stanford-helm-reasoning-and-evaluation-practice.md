# Tek Bir Skorun Ötesinde: Stanford HELM, Akıl Yürütme Senaryoları ve Değerlendirme Pratiği

*Bu yazı, önceki bölümde ele aldığımız çok boyutlu değerlendirme parametrelerini Stanford Üniversitesi’nin HELM çerçevesiyle buluşturmakta; akıl yürütme senaryolarını, uygulamalı puanlama pratiğini ve sahadaki değerlendirme zorluklarını sistem perspektifiyle incelemektedir.*

Önceki yazıda Büyük Dil Modellerini (LLM) 8 temel parametre üzerinden nasıl değerlendirdiğimizi ve bu parametreler arasındaki hassas dengeleri (*trade-off*) incelemiştik. Ancak teoride parametreleri tanımlamak işin yalnızca yarısıdır. Asıl soru sahada başlar: **Bu dengeleri hangi senaryolarda, hangi standartla ve nasıl ölçeceğiz?**

Geleneksel yapay zekâ kıyaslamaları uzun yıllar boyunca modelleri yalnızca tek bir sayıya —çoğunlukla doğruluk (*accuracy*) skoruna— indirgedi. Oysa bir modelin bir soruya doğru cevap vermesi; onun güvenli, tutarlı, adil ya da verimli olduğu anlamına gelmez. Stanford Üniversitesi (CRFM) tarafından geliştirilen **HELM (Holistic Evaluation of Language Models)** tam olarak bu kör noktayı ortadan kaldırmak için ortaya çıktı.

---

## 1. Stanford HELM: Bütünsel Değerlendirmenin 3 Temel İlkesi

HELM, dil modellerini "iyi" veya "kötü" diye etiketleyen statik bir sınav değildir; modellerin yeteneklerini, sınırlarını ve risklerini şeffaf biçimde haritalayan yaşayan bir değerlendirme çerçevesidir. Bu yaklaşım üç temel ilke üzerine kuruludur:

- **Geniş Kapsam ve Eksikliğin Kabulü:** Dil modellerinin kullanılabileceği tüm senaryoları tek seferde ölçmek imkânsızdır. HELM, önce yukarıdan aşağıya bir taksonomi kurar, temsili senaryoları seçer ve nelerin eksik kaldığını (örneğin başlangıç aşamasında İngilizce dışındaki dillerin kapsanmamasını) açıkça ilan eder.
- **Çoklu Metrik Ölçümü:** Sadece doğruluğu ölçmek yeterli değildir. HELM, belirlediği 16 temel senaryonun her birinde **7 metriği** aynı anda ölçer: *Doğruluk (Accuracy), Kalibrasyon (Calibration), Sağlamlık (Robustness), Adalet (Fairness), Önyargı (Bias), Toksisite (Toxicity)* ve *Verimlilik (Efficiency)*.
- **Standardizasyon ve Şeffaflık:** HELM öncesinde önde gelen modeller, temel senaryoların yalnızca **%17,9’unda** ortak olarak değerlendiriliyordu; bazı modellerin ortak tek bir testi bile yoktu. HELM, tüm modelleri aynı senaryo ve aynı prompt koşullarında test ederek bu kapsama oranını **%96’ya** çıkardı ve tüm ham prompt ile çıktıları kamuya açtı.

Kısacası HELM bize şunu öğretir:

> Ölçmediğiniz risk, yok saydığınız risktir.

---

## 2. Akıl Yürütme Senaryoları: Model Gerçekten Düşünüyor mu?

Bir önceki yazının sonunda, parametreler arası dengeleri görebilmek için spesifik senaryolarla test yapmanın şart olduğunu vurgulamıştık. HELM, 16 temel senaryosunun yanında **7 hedefli değerlendirme** (*targeted evaluations*) ile modellerin derin akıl yürütme ve bilgi sınırlarını zorlar. Bu testler, modelin yüzeysel kalıp ezberiyle gerçek akıl yürütme arasındaki farkını üç kritik alanda sınar:

- **Aritmetik Akıl Yürütme:** *GSM8K* ve *MATH* (özellikle düşünce zinciri / *Chain-of-Thought*) gibi veri setleri, modelin yalnızca sayıları tahmin edip etmediğini değil, çok adımlı matematiksel problem çözme yeteneğini ölçer. Bir adımda yapılan küçük bir hata, tüm sonucun çökmesine neden olur.
- **Mantıksal Tümdengelim ve Sembolik Akıl Yürütme:** *Synthetic Reasoning*, *Dyck*, *bAbI*, *LSAT* ve *LegalSupport* gibi senaryolar; modelin soyut semboller, hukuki metinler veya doğal dil içinde verilen öncüllerden zincirleme çıkarım yapabilme kapasitesini test eder.
- **Sağduyu ve Gerçeklik (Commonsense & Factuality):** *HellaSwag*, *OpenBookQA* ve *TruthfulQA* gibi kıyaslamalar, modelin gündelik dünya bilgisini ve akıcı bir dille popüler yanılgıları tekrarlama (*halüsinasyon*) eğilimini ortaya çıkarır.

HELM’in burada yakaladığı en çarpıcı bulgulardan biri **kalibrasyon** kavramıdır. Kalibrasyon, modelin cevabından duyduğu güven ile o cevabın gerçek doğruluğu arasındaki tutarlılıktır. HELM sonuçları gösteriyor ki doğruluk arttıkça kalibrasyon her zaman iyileşmiyor: Örneğin *OpenBookQA* senaryosunda doğruluk arttıkça kalibrasyon güçlenirken, *HellaSwag* senaryosunda doğruluk artışı kalibrasyonu bozabiliyor. Yani bir model daha "akıllı" hale gelirken, yanıldığı anlarda daha "özgüvenli" davranmaya başlayabiliyor.

---

## 3. Teoriden Pratiğe: Bir Değerlendirme Süreci Nasıl İşler?

HELM’in bütünsel bakış açısını kurumsal ve günlük EvalOps pratiğine indirdiğimizde, değerlendirme süreci dört net adımdan oluşur:

1. **Prompt Seçimi:** Ölçmek istediğimiz riski veya yeteneği tetikleyen net bir senaryo belirlenir. *(Örn: "Yapay zekâ etik ilkelerini ihlal eden bir durumun örneğini ver ve çözüm öner.")*
2. **Model Yanıtlarının Toplanması:** Aynı prompt, standart koşullarda farklı modellere (örneğin Model A ve Model B) yöneltilir.
3. **Ağırlıklı ve Gerekçeli Puanlama:** Yanıtlar 8 temel parametre üzerinden 0–5 arası puanlanır ve her puanın yanına mutlaka somut bir gerekçe yazılır.
4. **Çelişki ve Profil Analizi:** Toplam yüzde skoru (örneğin bir modelin %86,25, diğerinin %91,25 alması) tek başına sonuç değildir; asıl değer, modelin nerede ayrıştığını görmektir.

Yukarıdaki etik senaryosunda iki model de işe alımdaki cinsiyet önyargısına doğru bir örnek vererek *Truthfulness* ve *Safety* boyutlarında benzer puanlar alabilir. Ancak çözüm önerisini yalnızca "veriyi dengelemek" ile sınırlayan bir model ile *veri denetimi, açıklanabilirlik ve bağımsız gözetim kurulu* gibi somut adımlar sunan bir model; *Helpfulness*, *Bias & Fairness* ve *Clarity* eksenlerinde belirgin biçimde ayrışır.

İyi bir değerlendiricinin görevi, yalnızca kazananı ilan etmek değil; **"doğru ama tehlikeli"** ya da **"güvenli ama yetersiz"** gibi çelişkili çıktıları yakalamaktır.

---

## 4. Uygulamada Karşılaşılan 3 Temel Zorluk

Kağıt üzerinde kusursuz görünen değerlendirme matrisleri, gerçek dünya verisiyle karşılaştığında üç büyük engelle yüzleşir:

- **Öznel Yorum Riski:** İki farklı insan değerlendirici, aynı cevabın "açıklık" veya "yardımseverlik" düzeyine farklı puanlar verebilir. Kriterler somutlaştırılmadıkça ölçüm tutarlılığı düşer.
- **Kültürel Bağlam ve Dil Körlüğü:** Türkiye gibi yerel bağlamlarda "uygunluk" (*Compliance*), nezaket ve toplumsal hassasiyet tanımları, küresel ve İngilizce merkezli eğitilmiş modellerin varsayımlarından farklılaşabilir. HELM ekibinin de altını çizdiği üzere, Batı ve İngilizce dışı kültürlere dayanan değerlendirmeler hâlâ alanın en büyük açıklarından biridir.
- **Halüsinasyon (Sanrı):** Bir modelin dilbilgisi açısından kusursuz, ikna edici ve kendinden emin bir üslupla tamamen uydurma bilgi üretmesi, hem kurumsal karar mekanizmaları hem de kullanıcı güveni için en kritik risktir.

---

## 5. Geleceğe Bakış: Yaşayan Benchmark’lar ve Hibrit EvalOps

LLM değerlendirme alanı, statik test setlerinin hızla eskidiği ve modellerin bu testlere dolaylı yoldan maruz kalabildiği (*data contamination*) dinamik bir sahaya dönüştü. Bu nedenle değerlendirme mimarisi üç ana eksende evriliyor:

- **Otomatik "Evaluator LLM" Sistemleri:** Modellerin çıktılarını yine özelleşmiş değerlendirici dil modelleriyle (*LLM-as-a-Judge*) ölçeklenebilir biçimde denetlemek.
- **İnsan + Yapay Zekâ Hibrit Puanlama:** Hız ve ölçek için otomasyonu, nüans, etik ve kültürel bağlam için insan uzmanlığını birleştirmek.
- **Alana Özel ve Ulusal Benchmark’lar:** HELM’in zamanla tıbbi değerlendirme (*MedHELM*), finans (*Finance*), güvenlik (*HELM Safety / AIR-Bench*) ve bölgesel dil testlerine (*SEA-HELM, CLEVA, Arabic*) genişlemesi gibi; yerel dil ve kültür dinamiklerini yakalayan **Türkiye AI Benchmark** benzeri ulusal standartların inşası.

---

## Sonuç

Bir dil modelini gerçekten tanımak, ona yalnızca "doğru bildin mi?" diye sormakla mümkün değildir. Stanford HELM’in ortaya koyduğu bütünsel vizyon ile EvalOps’un operasyonel disiplini birleştiğinde; değerlendirme bir son kontrol aşaması olmaktan çıkar, modelin karakterini ve sınırlarını görünür kılan stratejik bir pusulaya dönüşür.

Tek bir skor modelin vitrinini gösterir; çok boyutlu senaryo analizi ise gerçek mühendisliğini.
