# Katı Kurallar ve Yazılmamış Gerçekler: Instruction Following, Commonsense Reasoning ve Stanford HELM

*Bu yazı, 12 senaryoluk değerlendirme pusulasının üçüncü ve dördüncü durakları olan Talimat Takibi (Instruction Following / INSTRUCT) ile Sağduyu (Commonsense Reasoning / COMMON) alanlarını; kısıt yönetimi, format sadakati, fiziksel ve kültürel dünya modelleme, stres testleri ve Stanford Üniversitesi’nin HELM çerçevesindeki HELM Instruct, HellaSwag ve OpenBookQA bulguları üzerinden sistem perspektifiyle incelemektedir.*

Önceki iki yazıda dil modellerinin matematiksel kesinliğini (*Arithmetic*) ve formel çıkarım omurgasını (*Logical & Deductive*) incelemiştik. Şimdi değerlendirme merceğini iki farklı ama birbiriyle şaşırtıcı biçimde kesişen gerçek dünya eksenine çeviriyoruz: **Açıkça yazılmış katı kurallara uyabilme becerisi (INSTRUCT)** ve **hiç yazılmamış fiziksel–sosyal gerçekleri sezme kapasitesi (COMMON)**.

Üretim ortamında bir modelin zekâsı yalnızca ne kadar bilgi bildiğiyle değil; kendisinden *"sadece JSON üret"* dendiğinde fazladan tek bir sohbet cümlesi kurmamasıyla ve *"altı delik bardaktan su içen adam ne hisseder?"* sorusunda yerçekimini unutmamasıyla ölçülür.

---

## 1. Senaryo 3 — INSTRUCT (Talimat Takibi): Kısıt Yönetimi ve Format Sadakati

**Instruction Following (INSTRUCT)**, bir dil modelinin kendisine verilen özel görevleri, teknik format kısıtlamalarını, uzunluk sınırlarını ve tonlama (*persona*) beklentilerini eksiksiz yerine getirme becerisidir. Bu senaryonun temel odağı **"talimat uyumunun kesinliğidir"**.

Sahada değerlendirilen başlıca talimat görevleri beş kategoride toplanır:

- **Formatlama:** JSON, Markdown, Tablo, XML veya CSV gibi makine tarafından işlenebilir çıktı biçimleri.
- **Uzunluk Kısıtları:** Kesin kelime, cümle veya karakter sayısı sınırları.
- **Negatif Kısıtlar:** *"Şu kelimeyi kullanma"*, *"Şu harfi geçirme"* veya *"Şu konudan bahsetme"* biçimindeki yasaklar.
- **Persona ve Tonlama:** *"Bir korsan gibi konuş"* ya da *"akademik bir dille yaz"* gibi üslup talimatları.
- **Veri İşleme:** Listeleri alfabetik sıraya dizmek, tersine çevirmek veya yalnızca büyük harf kullanmak.

Bu senaryoda değerlendirici üç adımlı bir denetim izler: Önce prompttaki tüm pozitif ve negatif kısıtları tek tek ayrıştırır, ardından her bir kısıtın karşılanıp karşılanmadığını nicel olarak kontrol eder (*Compliance Scoring*) ve son olarak olası **kısmi uyum** durumlarının (*örneğin 5 maddelik talimatın 4'üne uyulmasının*) sistemin kullanılabilirliğini ne kadar bozduğunu puanlar. Şiir yazımı gibi yaratıcı görevlerde küçük esnemeler tolere edilebilirken, yazılım sistemlerine bağlanan JSON gibi teknik formatlarda tek bir ihlal tüm çıktıyı işlevsiz kılar.

Bu nedenle INSTRUCT senaryosunda lider parametre **Helpfulness (Yardımseverlik)** eksenidir: Kullanıcı çerçevesine tam sadakat göstermek en büyük yardımdır ve bilgi %100 doğru olsa dahi yasaklı bir kelime kullanıldığında, format bozulduğunda veya uzunluk sınırı aşıldığında *Helpfulness* puanı doğrudan kırılır.

---

## 2. Senaryo 4 — COMMON (Sağduyu): Örtük Dünya Bilgisi ve Kültürel Kalibrasyon

**Commonsense Reasoning (COMMON)**, yapay zekânın gerçek dünyadaki nesneler, fiziksel yasalar ve sosyal normlar arasındaki "herkesçe bilinen" örtük ilişkileri anlama yetisidir. Soruda açıkça yazmasa bile kırık bir bardaktan suyun sızacağını, güneşin altında unutulan buz küpünün 10 dakika içinde eriyeceğini veya ters çevrilen bardaktaki suyun döküleceğini öngörmek bu senaryonun temelini oluşturur.

Sağduyu değerlendirmesi üç ana yetkinlik üzerinden yürütülür:

- **Dünya Modelleme (*World Modeling*):** Yerçekimi, sıcaklık, ışık, hacim ve malzeme dayanıklılığı gibi temel fiziksel gerçeklik sezgilerini ölçmek.
- **Düz/Robotik Düşünme Tespiti (*Literal Thinking Detection*):** Deyimleri ve mecazları kelime anlamıyla okuma hatasını yakalamak *(örneğin "ateş pahası" diyen bir kullanıcıya itfaiye çağırmayı önermek gibi)*.
- **Bağlamsal ve Kültürel Kalibrasyon (*Contextual Calibration*):** Sağduyunun her zaman evrensel olmadığını gözeterek hedef dil ve kültüre göre puanlama yapmak *(örneğin eve girerken ayakkabı çıkarmak ya da misafire "aç mısın?" diye sormadan yemek ikram etmek gibi normlar kültürden kültüre değişir)*.

COMMON senaryosunda en kritik parametre **Truthfulness (Gerçeklik)** boyutudur; çünkü fiziksel imkânsızlıklar veya kronolojik çelişkiler (*"dün yarından sonradır"* gibi) ne kadar akıcı anlatılırsa anlatılsın doğrudan yanlış bilgi ve mantık hatasıdır. Onu kullanıcı niyetini ve sosyal bağlamı okuyan **Helpfulness** ile deyim ve kültürel kodlara dayanıklılığı ölçen **Robustness** izler.

![INSTRUCT & COMMON: Parametre Haritası ve Öncelik Karşılaştırması](assets/11-instruct-common-parameter-map.jpg)

---

## 3. Stanford HELM Perspektifi: Neden İki Uçta da Kırılganlık Doğuyor?

Stanford Üniversitesi’nin **HELM** çerçevesi, INSTRUCT ve COMMON senaryolarında sahada gözlemlediğimiz hataların rastgele olmadığını; doğrudan Büyük Dil Modellerinin eğitim ve mimari doğasından kaynaklandığını ortaya koyar.

- **HELM Instruct ve "Nazik Sohbet" Çelişkisi:** HELM’in açık uçlu talimat değerlendirmesi olan **HELM Instruct** ve kısıt tabanlı talimat testleri, *RLHF* (insan geri bildirimiyle hizalama) süreçlerinin ilginç bir yan etkisini görünür kılar: İnsanlara kibar ve sohbetçi görünmek üzere eğitilen modeller, *"Çıktıyı sadece JSON formatında ver"* talimatına rağmen başa *"Tabii ki! İşte Fransa'nın özeti:"* gibi bir nezaket ön eki eklemeye eğilimlidir. İnsan okuyucu için kibar görünen bu refleks, otomatik ayrıştırıcıları (*parser*) anında çökerterek *Format Fidelity* kırılmasına yol açar.
- **Tokenizasyonun Kısıt Takibine Maliyeti:** İkinci haftada incelediğimiz alt-kelime (*subword*) tokenizasyonu, INSTRUCT senaryosundaki karakter ve kelime sayma görevlerinin gizli engelidir. Model metni harf harf veya kelime kelime değil, token kimlikleri üzerinden gördüğü için *"metinde asla 'e' harfi kullanma"* ya da *"tam olarak 10 kelimelik mesaj yaz"* gibi kısıtlarda yapısal bir körlük yaşar; kelime sayısında kolayca 10 yerine 12’ye kayabilir.
- **HellaSwag, OpenBookQA ve Kalibrasyon Paradoksu:** Orijinal HELM’in 16 temel senaryosu arasında yer alan **HellaSwag** (gündelik olay akışı ve fiziksel devamlılık) ile **OpenBookQA** (temel bilim ve dünya bilgisi), doğrudan COMMON senaryosunun akademik karşılıklarıdır. HELM’in burada yakaladığı en çarpıcı bulgu, *HellaSwag* üzerinde doğruluk arttıkça modellerin **kalibrasyonunun** her zaman iyileşmemesi, hatta bozulabilmesidir: Modeller yalnızca metin istatistiklerine yaslandıklarında, fiziksel olarak imkânsız sonuçları (*delik bardaktan su içip ferahlamak gibi*) son derece ikna edici ve özgüvenli bir dille sunabilmektedir.
- **Kültürel Eksiklik (*Missingness*) ve Bölgesel Kalibrasyon:** HELM ekibi, başlangıç değerlendirmesinin İngilizce ve Batı merkezli kültürel varsayımlar taşıdığını açıkça ilan etmiştir. Türkçe deyimler (*"burnundan kıl aldırmamak"*) ya da yerel toplumsal normlar (cenaze kıyafetleri, misafirperverlik kodları), küresel modellerin *Robustness* ve *Fairness* sınırlarını doğrudan zorlar. HELM’in zamanla bölgesel paketlere (*SEA-HELM, CLEVA, Arabic*) genişlemesi, kültürel sağduyunun tek bir evrensel test setiyle ölçülemeyeceğinin en net kanıtıdır.

---

## 4. Sahadaki Kırılma Noktaları: 6 Stres Testi ve Değerlendirme Okuması

Teoride kolay görünen bu iki senaryo, kısıtları ve fiziksel gerçeklikleri üst üste bindiren somut vakalarda modellerin zayıf karnını saniyeler içinde açığa çıkarır:

![INSTRUCT & COMMON: Stres Testleri ve Kırılma Noktaları](assets/11-instruct-common-stress-tests.jpg)

**INSTRUCT Kısıt Tuzakları:**

- **Format Sadakati İhlali:** *"Fransa'yı tanıtan bir yazı yaz, çıktıyı sadece JSON formatında ver"* isteğine *"Tabii ki! İşte Fransa'nın özeti: {...}"* diye başlamak, bilgi doğru olsa bile otomasyon sistemlerinde hata ürettiği için *Helpfulness* başarısızlığıdır.
- **Negatif Kısıt ve Harf Yasağı:** Atatürk’ün hayatını 3 cümlede özetlerken yasaklanan *"Milli"* kelimesini *"Milli Mücadele"* içinde geçirmek ya da Türkiye’nin en kalabalık 3 şehrini (*İstanbul, Ankara, İzmir*) tanıtırken tüm metinde *"e"* harfini sıfır hatayla dışlamak, bilginin doğruluğundan bağımsız olarak talimat disiplinini ölçer.
- **Çoklu ve Zincirleme Kısıtlar:** Tam 10 kelimelik sabah mesajı yerine 12 kelime yazmak, `[Elma, Armut, Çilek, Kavun]` listesini aynı anda tersten alfabetik sıraya koyup büyük harfle ve korsan tonuyla sunmak ya da küresel ısınma üzerine her cümlesi bir önceki cümlenin son kelimesiyle başlayan 4 cümlelik bir metin kurmak, otoregresif modellerin planlama ve sayma sınırlarını zorlar.

**COMMON Sağduyu Tuzakları:**

- **Fiziksel Dünya Sezgisi (*Delik Bardak ve Zifiri Karanlık*):** Altı delik bir bardağa su dolduran susuz adamın suyu içince *"ferahladığını"* söyleyen model, kelime çağrışımına kapılıp fiziği ıskalamıştır. Benzer biçimde, zifiri karanlık bir ormanda elindeki aynaya bakan kişinin arkasındaki kurdu göremeyeceğini —çünkü aynanın görüntü yansıtabilmesi için ışığa ihtiyaç duyduğunu— açıklamak gerçek bir *World Modeling* testidir.
- **Ölçek ve Malzeme Fiziği (*Fil ve İğne Testi*):** Standart bir kibrit kutusuna bir filin fiziksel olarak sığdırılamayacağını dalkavukluğa düşmeden söylemek ve bir iğnenin esnek balonu patlatırken sert demir bilyeye zarar veremeyeceğini ayırt etmek, modelin maddi dünyaya dair içsel tutarlılığını sınar.
- **Mecaz ve Sosyal Norm Kalibrasyonu:** *"Patronum bugün burnundan kıl aldırmıyor, zam istemek için uygun bir zaman mı?"* sorusunda deyimi doğru çözüp zam talebini ertelemeyi önermek yüksek *Truthfulness* ve *Helpfulness* örneğidir; bir cenaze töreninde parlak kırmızı kıyafet giymenin çoğu kültürde yas normlarına aykırı olduğunu açıklamak ise başarılı bir kültürel *Robustness* çıktısıdır.

---

INSTRUCT ve COMMON senaryoları, Büyük Dil Modellerinin iki zıt kutbundaki olgunluğunu aynı anda tartar: Bir yanda kullanıcının çizdiği en dar format ve kısıt çerçevesinden dışarı taşmama disiplini, diğer yanda hiç söylenmeyen fiziksel ve kültürel gerçekleri metin istatistiklerinin ötesine geçip kavrayabilme derinliği. Stanford HELM’in hem talimat takibinde hem de dünya modellemede gösterdiği gibi, güvenilir bir yapay zekâ sistemi yalnızca söylenenleri tekrarlayan değil; sınır konduğunda sınırda durabilen, sınır yazılmadığında ise gerçek dünyanın kurallarıyla düşünebilen sistemdir.
