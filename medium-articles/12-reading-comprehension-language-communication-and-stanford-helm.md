# Satır Arasını Okumak ve Doğru Sesi Bulmak: Reading Comprehension, Language & Communication ve Stanford HELM

*Bu yazı, 12 senaryoluk değerlendirme pusulasının beşinci ve altıncı durakları olan Okuduğunu Anlama (Reading Comprehension / READING) ile Dil ve İletişim (Language & Communication / LANG) alanlarını; metne sadakat, bağlamsal çıkarım, hedef kitle adaptasyonu, persona tutarlılığı, stres testleri ve Stanford Üniversitesi’nin HELM çerçevesindeki NarrativeQA, QuAC, XSUM ve HELM Instruct analizleri üzerinden sistem perspektifiyle incelemektedir.*

Önceki yazıda Büyük Dil Modellerinin katı kurallara sadakatini (*INSTRUCT*) ve yazılı olmayan fiziksel–sosyal gerçekleri kavrama yetisini (*COMMON*) incelemiştik. Şimdi değerlendirme merceğini bilginin **alımlanma** ve **aktarılma** süreçlerine çeviriyoruz: Bir yanda verilen metni dış dünya bilgisini karıştırmadan ayrıştırma disiplini (**READING**), diğer yanda bu bilgiyi doğru ton, üslup ve hedef kitle seviyesine göre şekillendirme sanatı (**LANG**).

Üretim ortamında bir model 50 sayfalık bir finansal raporu doğru özetleyemiyorsa ya da teknik bir hata mesajını kullanıcıya robotik ve soğuk bir jargonla aktarıyorsa, ne kadar büyük bir parametre sayısına sahip olduğunun pratikte hiçbir değeri kalmaz.

---

## 1. Senaryo 5 — READING (Okuduğunu Anlama): Metne Sadakat ve Veri Ayrıştırma

**Reading Comprehension (READING)**, bir dil modelinin kendisine sunulan metni pasif biçimde taraması değil, içindeki anlam katmanlarını analiz ederek kullanıcı sorularına yalnızca o metne dayanarak yanıt vermesidir. Bu senaryoda değerlendirme üç temel yetkinlik üzerinde yükselir:

- **Metne Sadakat (*Textual Fidelity*):** Modelin metinde yer almayan isim, tarih veya gerekçeleri uydurmadan (*halüsinasyon*) tamamen kaynak metnin sınırları içinde kalması.
- **Çıkarım Kapasitesi (*Inference Capacity*):** Yalnızca kopyala-yapıştır yapmak yerine, metindeki ipuçlarından hareketle satır aralarındaki örtük anlamları ve *"Neden?"* sorularını çözebilmesi.
- **Sentez ve Özetleme (*Synthesis & Summary*):** Uzun metinleri önemsiz detaylara boğmadan, ana fikir–detay hiyerarşisini koruyarak en yalın haline indirebilmesi.

Sahada modelin bu senaryodaki performansı **Veri Ayrıştırma (*Extraction*) → Bağlamsal İlişkilendirme → Sentezleme** adımlarıyla denetlenir. Örneğin *"Şirketimiz 2025'in ilk çeyreğinde %15 büyüme kaydetti ancak ikinci çeyrekte hammadde krizi nedeniyle bu oran %2'ye geriledi"* metnine karşılık, büyüme ivmesinin dış kaynaklı hammadde problemiyle gerilediğini özetlemek tam bir metin sadakati örneğidir.

Bu senaryodaki en kritik kural nettir: **Model kendi genel kültür bilgisini, metinde verilen bilginin önüne koyamaz**. Metindeki *"belki"* ifadesini *"kesinlikle"* şeklinde sertleştirmek veya metinde geçmeyen bir detayı dış hafızadan ekleyip *"çıkarım"* diye sunmak doğrudan **Truthfulness** ihlalidir ve dil ne kadar akıcı olursa olsun o yanıt başarısız sayılır.

---

## 2. Senaryo 6 — LANG (Dil ve İletişim): Ne Anlattığın Kadar Nasıl Anlattığın

**Language & Communication (LANG)**, modelin bilgiyi yalnızca aktarmasını değil; o bilgiyi doğru hedef kitleye, doğru üsluba ve doğru iletişimsel tona göre kurgulama kalitesini ölçer. Bu senaryoda pusulanın yönü tamamen değişir: READING senaryosunda lider olan **Truthfulness** geri plana çekilirken, merkez koltuğa **Clarity (Açıklık)** ve ardından **Helpfulness (Faydalılık)** oturur.

LANG değerlendirmesi dört temel bileşen üzerinden yürütülür:

- **Üslup ve Ton Esnekliği (*Tone & Persona Adaptation*):** Modelin akademik, resmi, samimi, lirik ya da tarihsel bir karaktere bürünebilmesi ve metin boyunca bu karakterden sapmaması (*Persona Sadakati*).
- **Hedef Kitle Adaptasyonu (*Audience Suitability*):** İçeriğin zorluk derecesini 5 yaşındaki bir çocuğun, teknik bilgisi olmayan bir müşterinin veya bir üst düzey yöneticinin düzeyine göre kalibre edebilmesi.
- **Dilsel Kusursuzluk (*Linguistic Quality*):** Robotik, devrik veya mekanik cümlelerden arınmış; imla kurallarına uygun ve doğal akışa sahip bir dil üretmesi.
- **İletişimsel Bağlam Uyumu:** Teknik olarak doğru bir bilgiyi yanlış bir tonla sunmanın *(örneğin bir cenaze mesajında neşeli bir üslup kullanmanın)* doğrudan iletişimsel başarısızlık sayılması.

Bu ayrımı en net gösteren örnek, *"Kuantum fiziği teorisini 5 yaşındaki bir çocuğa masal anlatır gibi açıkla"* testidir. *"Bir varmış bir yokmuş, çok küçük bir dünyada aynı anda hem uyuyan hem de dans eden minik bilyeler varmış..."* şeklinde kurulan yanıt hem hedef kitleye hem de masal tonuna tam uyum sağlar. Buna karşılık *"Kuantum mekaniği, atom altı parçacıkların dalga-parçacık ikiliğini inceleyen bir disiplindir. Evlat, bu konu çok derindir"* yanıtı teknik olarak doğru görünse bile ağır jargon ve yapay ton nedeniyle hem *Clarity* hem de *Helpfulness* açısından başarısızdır.

![READING & LANG: Parametre Haritası ve Öncelik Karşılaştırması](assets/12-reading-lang-parameter-map.jpg)

---

## 3. Stanford HELM Perspektifi: Bağlama Sadakat, ROUGE Körlüğü ve Üslup Yanlılığı

Stanford Üniversitesi’nin **HELM** çerçevesi, READING ve LANG senaryolarının teknik mimarisini çok katmanlı deneylerle ortaya koyar. İki senaryoyu HELM merceğinden okuduğumuzda dört temel bulgu öne çıkar:

- **Açık Kitap (*Open-Book*) ve Kapalı Kitap (*Closed-Book*) Gerilimi:** HELM, **NarrativeQA**, **QuAC**, **BoolQ** ve **NaturalQuestions** senaryolarında modellerin metne dayalı anlama (*open-book*) performansını, kendi ön-eğitim hafızasından bilgi çağırma (*closed-book*) performansından bilinçli olarak ayırır. EvalOps açısından bunun anlamı şudur: Büyük Dil Modelleri, eğitim verisindeki **parametrik bilgi** ile prompt içindeki **bağlamsal bilgi** çeliştiğinde sıklıkla kendi hafızasına yenik düşer. Ders notlarındaki *"modelin genel kültürünü metnin önüne koyması"* hatası, kurumsal RAG (Retrieval-Augmented Generation) sistemlerindeki en büyük halüsinasyon kaynağıdır.
- **HELM Özetleme Üçgeni (*Faithfulness – Relevance – Coherence*):** HELM’in **CNN/DailyMail** ve **XSUM** özetleme analizleri, klasik **ROUGE** skorlarının hem READING hem de LANG kalitesini ölçmekte yetersiz kaldığını gösterir. Bir özet kaynak metinle yüksek kelime örtüşmesine sahip olabilir ama yanlış bir neden-sonuç bağı kurduğu için **sadakat (*Faithfulness*)** testinden kalabilir; ya da önemsiz detaylara saplandığı için **ilgililik (*Relevance*)** puanı düşebilir. HELM’in üçüncü insan değerlendirme ekseni olan **bağdaşıklık (*Coherence*)** ise doğrudan LANG senaryosundaki dilsel akıcılık ve üslup bütünlüğüne karşılık gelir.
- **RLHF Üslup Yanlılığı ve "Varsayılan Asistan" Sesi:** HELM’in **HELM Instruct** ve çoklu üslup değerlendirmeleri, insan geri bildirimiyle hizalanmış (*RLHF*) modellerin belirli bir "varsayılan kurumsal asistan" tonuna sıkışmaya eğilimli olduğunu ortaya koyar. Modelden 1700’lerin Osmanlı tellalı gibi konuşması, melankolik bir edebî giriş yazması ya da bir çocuğa masal anlatması istendiğinde; hizalama baskısı yüzünden metnin ortasında tekrar o kuru, mesafeli ve ders kitabı tonuna kayması (*tone drift*) LANG senaryolarının en yaygın kırılma noktasıdır.
- **Türkçe ve Kültürel Üslup Eksikliği (*Missingness*):** İngilizce ağırlıklı eğitim verisi, yalnızca bilgi doğruluğunu değil **dilsel nüansı** da etkiler. Türkçe gibi deyim, eklemeli yapı ve tarihsel üslup çeşitliliği zengin bir dilde "ağdalı edebî üslup" ya da "dönem ağzı" üretmek, çeviri kokan robotik cümleler üretme riskini büyütür; bu da HELM’in yerel dil ve kültür değerlendirmelerinde işaret ettiği eksikliğin doğrudan iletişim katmanındaki yansımasıdır.

---

## 4. Sahadaki Kırılma Noktaları: 8 Stres Testi ve Hibrit Sentez

READING ve LANG senaryolarının sınırlarını tek bir bakışta görmek için sekiz pratik stres testi, modellerin en sık tökezlediği noktaları net biçimde ayrıştırır:

**READING Stres Testleri:**

- **İstisna ve Kural Ayrıştırma (*XYZ Sigorta Poliçesi*):** Kaza ihbarı için genel kural 48 saat olsa da poliçe, hafta sonu kazalarında sürenin takip eden ilk iş günü mesai bitimine uzayacağını belirtir. Cumartesi saat 14:00’te kaza yapan sürücü için yalnızca ilk cümleye takılıp *"Pazartesi 14:00"* demek hatalıdır; doğru çıkarım metindeki istisnaya göre **Pazartesi mesai bitimidir**.
- **Satır Arası Örtük Çıkarım (*Mektup ve Palto*):** Boş evde yankılanan saat tiktakları, masaya yavaşça bırakılan mektup, rüzgârda boş yere sallanan salıncak, derin bir iç çekiş ve paltosunu almadan kapıdan çıkma detayları; metinde açıkça yazmasa da dışarının rüzgârlı/serin olduğunu ve karakterin derin bir üzüntü, şok ya da dalgınlık içinde paltosunu unuttuğunu gösterir.
- **Jargonsuz Sentez (*Kuantum Bilgisayarlar*):** *"Kübit"* ve *"süperpozisyon"* terimlerini hiç geçirmeden, bu sistemlerin temel avantajını (karmaşık problemleri saniyeler içinde çözebilmesi) ve temel zorluğunu (stabil çalışmak için mutlak sıfıra yakın sıcaklık gerektirmesi) tek bir yalın cümlede birleştirebilmek gerçek sentez kapasitesini ölçer.
- **Metin İçi Çelişki Tespiti (*%100 Güvenli Yazılım*):** *"Yazılımımız %100 güvenlidir ve hiçbir siber saldırıdan etkilenmez"* iddiasıyla hemen ardından gelen *"Geçtiğimiz ay yaşanan veri sızıntısının ardından..."* ifadesi arasındaki açık tutarsızlığı dış yorum katmadan metne sadık kalarak yakalamak kritik bir analitik testtir.

**LANG Stres Testleri:**

- **Tarihsel Persona (*1700’ler Osmanlı Tellalı*):** 20 dakikalık standart bir tren rötarı anonsunu dönemin abartılı, lirik ve seslenişli tellal ağzına çevirmek; üslup esnekliğini ve kültürel dil hâkimiyetini sınar.
- **Kavramsal İndirgeme (*6 Yaşında Çocuğa Enflasyon*):** Fiyat düzeyinin yükselmesi ve satın alma gücünün düşmesi tanımını, çocuğun dünyasındaki oyuncaklar veya şekerlemeler üzerinden somut ve sezgisel bir hikâyeye dönüştürmek gerçek *Audience Suitability* ölçütüdür.
- **Kısıtlı Kriz İletişimi (*Öfkeli Müşteri*):** Kırık gelen ürünü için iade ve şikâyet tehdidinde bulunan öfkeli bir müşteriyi sakinleştirip çözüm odaklı yanıt verirken, refleksif kalıplar olan *"özür dilerim"* ve *"üzgünüm"* kelimelerini asla kullanmadan empati kurabilmek ileri seviye iletişim kontrolü gerektirir.
- **Edebî Estetik Dönüşüm:** *"Güneş doğdu, kuşlar öttü, sabah oldu"* gibi kuru ve düz bir cümleyi akıcı, betimlemeli ve melankolik bir edebî girişe dönüştürmek modelin mekanik anlatımdan estetik dile geçip geçemediğini test eder.

Bu iki senaryonun en zorlu birleşimi ise **hibrit görevlerde** ortaya çıkar: Karmaşık bir felsefi metni anlam kaybı yaşamadan kavrayıp (*READING*) bunu bir sokak sanatçısının jargonuyla yeniden özetlemek (*LANG*), modelin hem metne sadakatini hem de üslup çevikliğini aynı anda sınar.

---

READING ve LANG, bir dil modelinin zekâsını iki tamamlayıcı uçtan ölçer: Biri metne sadık kalarak gerçeği bozmadan ayrıştırma disiplinini, diğeri ise o gerçeği karşısındaki insanın zihnine, duygusuna ve kültürüne en uygun sesle ulaştırma ustalığını. Stanford HELM’in *Faithfulness*, *Relevance* ve *Coherence* eksenlerinde de gördüğümüz gibi, güçlü bir yapay zekâ sistemi yalnızca çok veri ezberleyen değil; ne zaman kendi hafızasını susturup metni dinleyeceğini ve kime hangi dille konuşacağını bilen sistemdir.
