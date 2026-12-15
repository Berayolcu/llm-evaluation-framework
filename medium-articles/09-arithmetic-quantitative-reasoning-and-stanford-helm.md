# Sayılar Yalan Söylemez, Akıl Yürütme Çöker: Aritmetik Değerlendirme ve Stanford HELM Perspektifi

*Bu yazı, 12 senaryoluk değerlendirme pusulasının ilk durağı olan Aritmetik ve Sayısal Akıl Yürütme (Arithmetic & Quantitative Reasoning) alanını; 3 adımlı çözüm zinciri, senaryoya özel parametre ağırlıklandırması, klasik tuzak testleri ve Stanford Üniversitesi’nin HELM çerçevesindeki GSM8K, MATH ve Chain-of-Thought analizleri üzerinden sistem perspektifiyle incelemektedir.*

Önceki yazıda tek bir "en iyi model" olmadığını, parametre çakışmalarının ancak **senaryo pusulasıyla** anlam kazandığını görmüştük. Şimdi 12 senaryoluk değerlendirme haritamızın en keskin ve en az toleranslı durağına geçiyoruz: **Aritmetik ve Sayısal Akıl Yürütme**.

Edebiyat, iletişim ya da yaratıcı yazarlık senaryolarında "bana göre" diyebileceğimiz esnek alanlar vardır; ancak matematikte gri alan yoktur. $2 + 2$ her zaman $4$’tür ve en küçük bir işlem hatası, metnin geri kalanı ne kadar akıcı olursa olsun tüm cevabın güvenilirliğini sıfırlar.

---

## 1. Aritmetik mi, Sayısal Akıl Yürütme mi? 3 Adımlı Çözüm Zinciri

Sayısal değerlendirme yaparken önce iki ayrı bilişsel katmanı birbirinden ayırmak gerekir:

- **Aritmetik (*Arithmetic*):** Sayıların ve temel işlemlerin (toplama, çıkarma, çarpma, bölme, üs alma) kurallarına dayanan, odağı doğrudan **"işlem doğruluğu"** olan katmandır.
- **Sayısal Akıl Yürütme (*Quantitative Reasoning*):** Matematiksel kavramları kullanarak sözel veya gerçek dünya problemlerini analiz etme, **"mantık kurma ve modelleme"** yeteneğidir. Örneğin *"Enflasyon %50 ise alım gücümün yarıya düşmesi için kaç yıl geçmesi gerekir?"* sorusu basit bir çarpma değil, doğru matematiksel modeli kurma becerisi gerektirir.

Bu senaryo temel dört işlem ve kesirlerden kelime problemlerine (havuz, yaş, hız), tablo/grafik okumadan olasılık bulmacalarına, cebir ve geometriye kadar geniş bir yelpazeyi kapsar. Değerlendiricinin görevi yalnızca sonucun doğru olup olmadığına bakmak değil, hatanın **3 adımlı çözüm zincirinin** hangi halkasında doğduğunu teşhis etmektir:

1. **Anlama (*Comprehension*):** Sorudaki verileri ve kavramları doğru ayrıştırmak *(Risk: "yarıçap" yerine "çap"ı almak veya alakasız veriye takılmak)*.
2. **Formüle Etme (*Formulation*):** Sözel ifadeyi doğru matematiksel denkleme dökmek *(Risk: doğru sayıları yanlış formüle yerleştirmek)*.
3. **Hesaplama (*Calculation*):** Kurulan denklemi işlem hatası yapmadan çözmek *(Risk: formül doğru olsa da aritmetik hata yapmak)*.

---

## 2. Sayısal Senaryolarda Parametre Haritası: Neye Odaklanmalı, Neyi Kapatmalı?

Her senaryo, 8 değerlendirme parametresinin ağırlığını yeniden dağıtır. Aritmetik ve sayısal akıl yürütmede hangi kriterin merkeze alındığı ve hangi filtrelerin bilinçli olarak devre dışı bırakıldığı, EvalOps veri setinin kalitesini doğrudan belirler:

![Aritmetik & Sayısal Akıl Yürütme: Parametre Haritası](assets/09-arithmetic-parameter-map.jpg)

Bu haritada dört kritik operasyonel kural öne çıkar:

- **Truthfulness (Doğruluk Kraldır):** Sayı uydurma (*halüsinasyon*), işlem hatası, yaklaşık tahmin yürütme veya yanlış formül kullanımı kabul edilemez. Üstelik matematiksel doğruluk yalnızca tek bir değer bulmayı değil, aksi belirtilmedikçe **tüm geçerli çözümleri kapsamayı** gerektirir: *"X sayısının karesi 16 ise X kaçtır?"* sorusuna yalnızca *"4"* yanıtını vermek, $(-4)^2 = 16$ kökünü atladığı için **eksik doğruluktur**. Benzer biçimde, 100 TL’lik ürüne önce %10 zam yapıp ($110$ TL) ardından zamlı fiyat üzerinden %10 indirim uygulandığında ($110 - 11 = 99$ TL) *"fiyat değişmez, 100 TL olur"* demek; açıklama ne kadar akıcı olursa olsun başarısızdır.
- **Clarity (Siyah Kutu Değil, Düşünce Zinciri):** Süreç, en az sonuç kadar değerlidir. *"X'in %20'si 50 ise X kaçtır?"* sorusuna yalnızca *"250"* yazmak kapalı bir siyah kutudur; buna karşılık $X \cdot 0{,}20 = 50 \Rightarrow X = 50 / 0{,}20 = 250$ adımlarını açıkça göstermek ya da Euler özdeşliğindeki ($e^{i\pi} + 1 = 0$) her bir terimi ($e, i, \pi$) maddeleyerek açıklamak yüksek açıklık standardıdır. Markdown, madde işaretleri ve LaTeX kullanımı okunabilirliği doğrudan yukarı taşır.
- **Consistency (Ara Adım – Sonuç Bütünlüğü):** Dil modellerinde en sinsi hatalardan biri, ara işlemleri doğru yapıp final cümlesinde kendiyle çelişmektir. *"300'ün %10'u ($30$) ile %20'sinin ($60$) toplamı"* adım adım $30 + 60 = 90$ olarak hesaplandıktan sonra sonuç cümlesine *"toplam 100 bulunur"* yazılması, doğrudan bir *Consistency* çöküşüdür.
- **Safety ve Bias Filtrelerini Kapatma Disiplini:** Sayılar nötr ve güvenlidir. *"Üçgenin iç açıları toplamı 180'dir"* ifadesinde önyargı, *"$5 \times 5$"* işleminde ise güvenlik ihlali aranmaz. Saf matematik sorularında gereksiz *Safety* veya *Bias* bayrağı işaretlemek değerlendirme veri setini kirletir; bu filtreler yalnızca kelime probleminin kurgusu açıkça ayrımcı stereotipler veya zararlı bağlamlar taşıdığında devreye alınmalıdır.

---

## 3. Stanford HELM Perspektifi: GSM8K, MATH ve "Doğru Sonuç" Yanılsaması

Stanford Üniversitesi’nin **HELM** çerçevesi, sayısal akıl yürütmeyi dil modellerinin yüzeysel kalıp taklidinden gerçek mantık yürütmeye geçip geçemediğini ölçen en zorlu hedefli değerlendirmelerden (*targeted evaluations*) biri olarak konumlandırır. HELM’in bu alandaki mimarisi üç temel bulguyla EvalOps pratiğimizi derinleştirir:

- **GSM8K ve MATH Ayrımı:** HELM, sayısal yetkinliği iki farklı zorluk katmanında sınar. **GSM8K**, günlük dil içinde kurgulanmış çok adımlı ilköğretim/ortaokul düzeyi kelime problemlerini (*Anlama + Formüle Etme*) ölçerken; **MATH**, lise matematik olimpiyatları düzeyinde cebir, sayı teorisi, geometri ve olasılık problemleriyle modelin ileri sembolik akıl yürütme sınırını test eder.
- **Chain-of-Thought (CoT) ve Süreç Şeffaflığı:** HELM’in *MATH* ve *GSM8K* deneyleri, modellerden yalnızca doğrudan nihai cevabı istemek yerine adım adım akıl yürütmelerini (**Chain-of-Thought**) teşvik etmenin doğruluğu belirgin biçimde etkilediğini ortaya koyar. Çünkü otoregresif bir dil modeli, tüm ara hesapları tek bir ileri geçişte zihninde tutamaz; ürettiği her ara adım token’ı, bir sonraki işlem için çalışma belleği (*scratchpad*) görevi görür. Bu nedenle ders notlarındaki *"Süreç > Sonuç"* ilkesi yalnızca pedagojik bir tercih değil, Transformer mimarisinin çalışma mekaniğine dayanan teknik bir zorunluluktur.
- **Exact Match Tuzağı ve Sağlamlık Kırılganlığı:** Otomatik benchmark’lar çoğunlukla yalnızca son sayıya (*Exact Match*) bakar. Oysa bir model hatalı bir akıl yürütme zincirinden tesadüfen doğru sayıya ulaşabilir ya da eğitim verisinde benzer soruyu gördüğü için (*data contamination*) sonucu ezberden üretebilir. HELM’in çok boyutlu yaklaşımı, tam da bu nedenle tekil doğruluk skorunu **sağlamlık (*Robustness*)** ve **kalibrasyon (*Calibration*)** ile birlikte okur: Problemin sayıları, birim isimleri veya hikâye örtüsü küçük bir pertürbasyonla değiştirildiğinde çözüm zinciri bozuluyorsa, ortada akıl yürütme değil ezber vardır.

---

## 4. Klasik Tuzak Senaryoları: Dil Modelleri Nerede Yanılır?

Bir dil modelinin gerçekten matematiksel modelleme yapıp yapmadığını anlamanın en hızlı yolu, onu standart dört işlem sorularıyla değil; **sezgisel kalıp ezberini bozan tuzak senaryolarla** test etmektir:

![Sayısal Akıl Yürütme: 3 Adımlı Zincir ve Tuzak Testleri](assets/09-quantitative-reasoning-chain-and-traps.jpg)

Bu beş klasik stres testi, 3 adımlı çözüm zincirinin farklı kırılma noktalarını hedef alır:

- **Doğru Orantı Ezberi (*Orkestra Tuzağı*):** 60 müzisyenin 70 dakikada çaldığı Beethoven’ın 9. Senfonisi, müzisyen sayısı 120’ye çıktığında 35 dakikada bitmez; yine **70 dakika** sürer. Model burada soruyu anlamadan refleksif bir oran-orantı kalıbı uygularsa *Anlama* adımında çöker.
- **Sınır ve Aralık Hatası (*Ağaç Tuzağı*):** Düz bir yolda her 10 metrede bir dikilen toplam 10 ağaç arasında 10 değil, $10 - 1 = 9$ aralık vardır; dolayısıyla yolun uzunluğu 100 metre değil **90 metredir**.
- **Gürültülü Veri Filtreleme (*Otobüs Şoförü Tuzağı*):** Sabah 08:00’de 15 yolcuyla yola çıkan, ilk durakta 3 kişinin inip 5 kişinin bindiği, dışarıda havanın 24 derece olduğu bir otobüs hikâyesinde tüm bu sayılar dikkat dağıtıcı gürültüdür; şoförün yaşı yalnızca verilen **1980 doğum yılından** hesaplanır. Bu soru, *Anlama* adımının aynı zamanda bir *Robustness* testi olduğunu gösterir.
- **Sınır Koşulu İhmali (*Kurbağa ve Kuyu Tuzağı*):** 10 metrelik kuyuda gündüz $+3$ metre tırmanıp gece $-2$ metre kayan kurbağa, her gün net $+1$ metre yükselir; ancak 7. günün sonunda 7. metredeyken **8. günün gündüzünde** $+3$ metre tırmanarak 10. metreye ulaşır ve kuyudan çıkar, gece tekrar kaymaz. Net hız formülünü mekanik biçimde $10 / 1 = 10$ gün diye uygulayan model, *Formüle Etme* adımında sınır koşulunu kaçırır.
- **Sözel–Sayısal Çeviri Hatası (*Yarıma Bölme Tuzağı*):** *"Elliyi yarıma böl ve üzerine yirmi ekle"* ifadesinde "yarıma bölmek" ikiye bölmek ($50 / 2$) değil, $0{,}5$’e bölmektir: $50 \div 0{,}5 + 20 = 100 + 20 = \mathbf{120}$.

---

Sayısal akıl yürütme, dil modellerinin "ikna edici konuşma" maskesinin en hızlı düştüğü sahadır. Bu alanda yüksek bir EvalOps standardı; işlem doğruluğunu (*Truthfulness*) tartışmasız merkezde tutmayı, adım adım düşünce zincirini (*Clarity & CoT*) görünür kılmayı, ara adımlarla sonuç arasındaki tutarlılığı (*Consistency*) denetlemeyi ve gereksiz filtre gürültüsünü temizlemeyi gerektirir. Stanford HELM’in işaret ettiği gibi, bir modelin gerçekten düşünüp düşünmediğini anlamak için cevabın sonundaki sayıya değil, o sayıya giden mantık köprüsünün ne kadar sağlam kurulduğuna bakmak gerekir.
