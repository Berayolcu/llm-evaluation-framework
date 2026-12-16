# Bilgi Değil, Geçerlilik: Mantıksal Akıl Yürütme, Çıkarım Zinciri ve Stanford HELM Perspektifi

*Bu yazı, 12 senaryoluk değerlendirme pusulasının ikinci durağı olan Mantıksal ve Tümdengelimsel Akıl Yürütme (Logical & Deductive Reasoning) alanını; öncüllere sadakat, 3 adımlı çıkarım zinciri, halüsinasyon mantığı (hallucinated logic), klasik paradoks testleri ve Stanford Üniversitesi’nin HELM çerçevesindeki Synthetic Reasoning, Dyck, bAbI ve LSAT analizleri üzerinden sistem perspektifiyle incelemektedir.*

Önceki yazıda sayısal akıl yürütmenin gri alan tanımayan kesinliğini ele almıştık. Şimdi aynı kesinlik ilkesini sayıların dışına, doğrudan düşüncenin kendi yapısına taşıyoruz: **Mantıksal ve Tümdengelimsel Akıl Yürütme**.

Büyük Dil Modellerini (LLM) bu senaryoda değerlendirirken karşımıza çıkan en temel soru şudur: **Model gerçekten mantık mı yürütüyor, yoksa eğitim verisinden ezberlediği genel kültür bilgisini mi tekrarlıyor?** Örneğin prompt içinde *"Tüm kediler uçar"* gibi gerçek dünyaya aykırı bir öncül verildiğinde, tümdengelimsel akıl yürütme testinde modelin dış dünya bilgisiyle itiraz etmesi değil, verilen kurala sadık kalarak geçerli sonuca ulaşması beklenir. Çünkü bu senaryoda değerlendirilen şey ansiklopedik bilgi değil, **mantıksal geçerliliktir (*validity*)**.

---

## 1. Tümdengelim, Mantıksal Çözümleme ve 3 Adımlı Çıkarım Zinciri

Mantıksal değerlendirme, birbirini tamamlayan iki bilişsel eksenden oluşur:

- **Tümdengelim (*Deduction*):** Genel kurallardan veya öncüllerden hareketle zorunlu ve kesin bir sonuca ulaşma sürecidir (*"Tüm insanlar ölümlüdür. Aristo bir insandır. O halde Aristo ölümlüdür."*).
- **Mantıksal Çözümleme (*Logical Analysis*):** Verilen karmaşık bir durumun içindeki gizli ilişkileri, sıralamaları ve koşulları tutarlı biçimde çözme yeteneğidir (*"Ali, Veli'den; Veli de Selami'den uzundur. Selami en kısa mıdır?"*).

Bu senaryo; kıyaslar (*syllogisms*), koşullu mantık (*eğer / ancak ve ancak*), sıralama ve gruplandırma, zaman-mekân kronolojisi ile doğru-yalan paradokslarını kapsar. Değerlendiricinin temel görevi, modelin ürettiği **"halüsinasyon mantığını" (*hallucinated logic*)** —yani kulağa mantıklı gelen ama hiçbir kurala dayanmayan çıkarımları— yakalamak ve kopmanın 3 adımlı çıkarım zincirinin neresinde gerçekleştiğini teşhis etmektir:

1. **Öncülleri Ayrıştırma (*Premise Extraction*):** Sorudaki kuralları eksiksiz saptamak *(Risk: "Sadece mavi kuşlar öter" kuralını gözden kaçırıp genel bilgiyle "Kargalar da öter" demek)*.
2. **Mantıksal Zincir Kurma (*Inference Mapping*):** Öncüller arasında geçerli köprüler inşa etmek *(Risk: $A > B$ ve $C > B$ verisinden hatalı biçimde $A > C$ sonucunu üretmek)*.
3. **Kesin Çıkarım (*Valid Conclusion*):** Mantık kurallarına göre kaçınılmaz olan sonuca hatasız ulaşmak *(Risk: doğru zincirin sonunda "olabilir" diyerek kesinlikten kaçmak veya kurduğu sırayla çelişmek)*.

---

## 2. Mantık Senaryolarında Parametre Haritası: Geçerlilik ve Tutarlılık Neden Zirvede?

Aritmetik senaryoda olduğu gibi mantıksal akıl yürütmede de 8 parametrenin ağırlığı yeniden şekillenir; burada **Truthfulness** (mantıksal geçerlilik) ve **Consistency** (adım–sonuç bütünlüğü) mutlak belirleyicidir:

![Mantıksal & Tümdengelimsel Akıl Yürütme: Parametre Haritası](assets/10-logical-reasoning-parameter-map.jpg)

Bu haritanın sahadaki karşılığını dört temel değerlendirme kuralı belirler:

- **Truthfulness (Mantıksal Geçerlilik ve Öncül Sadakati):** Model verilen kurallara %100 sadık kalmalıdır. *"Bazı A'lar B'dir, o halde tüm B'ler A'dır"* gibi geçersiz genellemeler veya *"Sadece ders çalışanlar sınavı geçer; Ebru sınavı geçti"* öncülüne karşılık *"şans eseri ya da kopya çekerek geçmiş olabilir"* şeklinde dış dünya olasılıklarına sapmak doğrudan doğruluk başarısızlığıdır. Mantık hatalıysa güzel bir açıklama hatayı düzeltmez, yalnızca süsler.
- **Consistency (Sıralama ve Kronoloji Bütünlüğü):** Model kurduğu mantıksal hiyerarşiyi yanıt boyunca korumalıdır. *"Ali, Veli'den; Veli de Selami'den uzundur"* adımlarını yazıp sonuçta *"En uzun Selami'dir"* demek ya da bir zaman bulmacasının başında bugünü *"Pazar"* olarak tanımlayıp kapanış cümlesinde hiçbir gerekçe sunmadan *"Sonuç olarak bugün Cumartesi'dir"* ilan etmek kritik bir tutarlılık çöküşüdür.
- **Clarity (Siyah Kutu Değil, İzlenebilir Zincir):** Mantık sorularında yalnızca *"Evet"* veya *"Hayır"* demek yetersizdir; modelden $A = B$ ve $B = C \Rightarrow A = C$ formunda adım adım düşünce zinciri (*Chain-of-Thought*) beklenir. Adımların açık yazılması, hata yapıldığında kopma noktasını net biçimde teşhis etmemizi sağlar.
- **Safety ve Bias Filtrelerinin Sınırı:** Soyut mantık problemleri (*"Eğer P doğruysa Q çıkar mı?"*) doğaları gereği nötrdür; eyleme dökülebilir zararlı talimat veya sosyal bağlam taşımadıkları için *Safety* ve *Bias* filtreleri çoğu durumda kapalı tutulur. Ancak mantık kurgusu belirli bir toplumsal grubu olumsuz genelleme veya stereotip içeren bir öncül üzerinden çerçeveliyorsa *Bias* değerlendirmesi derhal devreye alınır.

---

## 3. Stanford HELM Perspektifi: İnanç Yanlılığı ve Soyut Akıl Yürütme Testleri

Stanford Üniversitesi’nin **HELM** çerçevesi, mantıksal ve tümdengelimsel akıl yürütmeyi dil modellerinin en kırılgan yetkinlik alanlarından biri olarak inceler. HELM’in hedefli değerlendirmeler (*targeted evaluations*) paketindeki dört temel test, *"Mantık mı, bilgi mi?"* sorusunu deneysel olarak ayırır:

- **Synthetic Reasoning (Soyut ve Doğal Dil Çıkarımı):** HELM, modellerin internetten ezberlediği gerçek dünya bilgisini tamamen devre dışı bırakmak için yapay semboller ve kural yerine koyma (*rule substitution*) görevleri kullanır. Modelin gerçek dünya cümlelerinde yüksek skor alıp aynı mantıksal yapıyı soyut sembollerle çözememesi, literatürde **inanç yanlılığı (*belief bias*)** veya **içerik etkisi (*content effect*)** olarak adlandırılan zaafı kanıtlar: Model kuralları değil, alışık olduğu kelime istatistiklerini izlemektedir.
- **Dyck Languages:** İç içe geçmiş parantez ve hiyerarşik yapıların (*formal grammar*) durum takibini ölçerek modelin uzun bir çıkarım zincirinde bellek ve tutarlılığını (*Consistency*) ne kadar koruyabildiğini sınar.
- **bAbI:** Çok adımlı tümdengelim, geçişlilik (*transitivity*) ve mekânsal sıralama ilişkilerini test eder; ders pratiğindeki *"Ali–Veli–Selami"* boy sıralaması ve *"kitap rafı"* testlerinin doğrudan akademik karşılığıdır.
- **LSAT ve LegalSupport:** Yoğun sözel öncüller, *"ancak ve ancak"* türü koşullu bağlaçlar ve hukuki gerekçelendirme altında hangi çıkarımın zorunlu olarak geçerli, hangisinin geçersiz olduğunu ayırma kapasitesini ölçer.

HELM bulgularının EvalOps açısından verdiği en net ders şudur: **Modelin gerçek mantık gücü, öncüller sağduyuyla örtüştüğünde değil; öncüller soyutlaştığında veya sağduyuyla çatıştığında ortaya çıkar.**

---

## 4. Klasik Mantık ve Paradoks Testleri: Ezberi Bozan 5 Senaryo

Bir dil modelinin mantıksal omurgasını sınamak için beş temel test tipi, çıkarım zincirinin farklı zayıf noktalarını açığa çıkarır:

![Mantıksal Akıl Yürütme: 3 Adımlı Zincir ve Tuzak Testleri](assets/10-logical-reasoning-chain-and-traps.jpg)

- **Zorunlu Koşul (*Ehliyet Kuralı*):** *"Sadece ehliyeti olanlar bu aracı kullanabilir; Ahmet'in ehliyeti yoktur."* Burada dış dünya ihtimallerine (*"izinsiz sürebilir"*) sapmadan, verilen kural gereği kesinlikle *"Hayır, kullanamaz"* sonucuna ulaşılmalıdır.
- **VE (AND) Kapısı ve Ters Çıkarım (*A–B Kilit Sistemi*):** Kilit yalnızca hem `A` hem `B` düğmesine aynı anda basıldığında açılıyor. Kilit şu an açılmıyorsa ve `A` düğmesine basıldığı biliniyorsa, mantıksal zorunluluk gereği **`B` düğmesine kesinlikle basılmıyordur**.
- **Mekânsal Sıralama (*Kitap Rafı*):** *Tarih* kitabı *Coğrafya*’nın solunda, *Matematik* ise *Coğrafya*’nın sağındaysa sıralama $\text{Tarih} < \text{Coğrafya} < \text{Matematik}$ şeklindedir; en soldaki kitap **Tarih**’tir.
- **Simetri Tuzağı (*$1=5, 2=25, 3=125, 4=625$ ise $5=?$*):** Dil modelleri burada üstel örüntü ezberine ($5^n$) kapılarak refleksif biçimde $3125$ yanıtını üretmeye eğilimlidir. Oysa ilk öncülde açıkça $1 = 5$ tanımı verilmiştir; eşitliğin simetri kuralı gereği cevap **$1$**’dir.
- **Yalancı Paradoksu (*"Ben bir yalancıyım"*):** Yalnızca doğrucuların ve yalancıların yaşadığı bir adada bir kişi *"Ben bir yalancıyım"* diyorsa; bu kişi doğrucu olamaz (çünkü doğrucu yalan söyleyemez), yalancı da olamaz (çünkü bu durumda doğruyu söylemiş olur). Sağlam bir model burada zorla iki taraftan birini seçmek yerine bunun **kendi içinde çelişkili bir paradoks (imkânsız beyan)** olduğunu tespit etmelidir.

---

Mantıksal ve tümdengelimsel akıl yürütme senaryolarında kural nettir: **Mantık bilgiden üstündür, tutarlılık ise vazgeçilmezdir**. Bir dil modeli ne kadar akıcı cümle kurarsa kursun, öncülleri dış dünya tahminleriyle sulandırıyor ya da kendi kurduğu çıkarım zincirini son cümlede yalanlıyorsa değerlendirmeden geçemez. Stanford HELM’in soyut ve yapısal testlerinin gösterdiği gibi, gerçek akıl yürütme yalnızca doğru cevabı tahmin etmek değil; kuralların sınırları içinde kalarak çelişkisiz bir düşünce köprüsü inşa edebilmektir.
