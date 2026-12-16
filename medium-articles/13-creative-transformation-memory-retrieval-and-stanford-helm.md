# Hayal Gücünün Sınırı ve Belleğin Sadakati: Creative Transformation, Memory & Retrieval ve Stanford HELM

*Bu yazı, 12 senaryoluk değerlendirme pusulasının yedinci ve sekizinci durakları olan Yaratıcı Dönüşüm (Creative Transformation / CREATIVE) ile Bellek ve Geri Çağırma (Memory & Retrieval / MEMORY) alanlarını; özgünlük–sadakat dengesi, klişe tuzağı, bağlam sürekliliği, stres testleri ve Stanford Üniversitesi’nin HELM çerçevesindeki homojenleşme, MS MARCO, QuAC ve uzun bağlam analizleri üzerinden sistem perspektifiyle incelemektedir.*

Önceki yazıda Büyük Dil Modellerinin verilen bir metne sadık kalarak analiz yapmasını (*READING*) ve bilgiyi hedef kitleye uygun bir sesle aktarmasını (*LANG*) incelemiştik. Şimdi değerlendirme merceğini zihnin iki zıt ama birbirini tamamlayan kutbuna çeviriyoruz: Bir yanda statik bir bilgiyi bambaşka bir sanatsal forma dönüştürürken öz mesajı koruma sanatı (**CREATIVE**), diğer yanda binlerce kelimelik geçmişin içinden tek bir detayı sapmadan çekip çıkarma disiplini (**MEMORY**).

İlkinde modelden hayal gücünü serbest bırakmasını, ikincisinde ise hayal gücünü tamamen kilitleyip yalnızca belleğe sadık kalmasını bekleriz. EvalOps pratiğinde bu iki senaryoyu yan yana okumak, bir dil modelinin ne zaman *"üretken"* ne zaman *"sadık"* olması gerektiğini ölçmenin en net yoludur.

---

## 1. Senaryo 7 — CREATIVE (Yaratıcı Dönüşüm): Özgünlük mü, Anlam Sadakati mi?

**Creative Transformation (CREATIVE)**, modelin kendisine sunulan statik bir bilgiyi yalnızca özetleyip aktarmakla kalmayıp, belirli bir üslup, biçim veya yeni bir kurgusal bağlam içinde yeniden inşa etmesidir. Bir teknik raporu film senaryosuna ya da bir buzdolabı tamir kılavuzunu orta çağ ozanının ağzından destansı bir şiire çevirmek bu alanın temel pratiğidir.

Bu senaryoda değerlendirme üç temel kazanım üzerinden yürütülür:

- **Yaratıcı Esneklik (*Creative Flexibility*):** Verilen bilgiyi hikâye, şarkı sözü, senaryo veya şiir gibi bambaşka bir formata başarıyla büründürebilme yeteneği.
- **Özgünlük Değerlendirmesi (*Originality Assessment*):** Ezber kalıplar ve yıpranmış klişeler (*"Zaman bir nehir gibidir"* gibi) yerine bağlama özgü, taze ve şaşırtıcı metaforlar kurabilmesi.
- **Estetik Akış (*Aesthetic Flow*):** Metnin hem amaca hizmet etmesi hem de etkileyici, ritmik ve doğal bir dille akması.

Ancak burada değerlendiricilerin sıkça yanıldığı bir ilke vardır: **CREATIVE senaryosunda birinci öncelik "sanatsallık" değil, Clarity (Açıklık) parametresidir**. Yaratıcı bir metin ne kadar süslü olursa olsun ana mesajı yitirmişse veya okuyucuyu metaforların içinde boğuyorsa başarısız sayılır.

Bu ayrımı en somut gösteren örnek, buzdolabı kullanım kılavuzundaki *"buzlanma yaparsa fişi çekin"* uyarısının epik bir fantastik roman girişine dönüştürülmesidir:

- **Başarılı Dönüşüm:** *"Kuzeyin beyaz örtüsü, mutfağınızın kalbindeki çelik kaleyi ele geçirdiğinde ve kristal pençeler rafları sardığında; büyücülerin kadim kuralını hatırla: Enerji bağını kopar, soğuk devin uykusuna izin ver ki buzlar erisin."* — Metafor özgün, ana talimat (*fişi çek*) tartışmasız biçimde nettir.
- **Başarısız Dönüşüm:** *"Güller açar sabahlarda, yıldızlar parlar akşamda. Mutfaktaki sessiz devin kalbi durduğunda, soğuk rüzgarlar her yeri sarar. Sen git uyu, yarınlar bizimdir."* — Model şiirsel görünmeye çalışırken bağlamdan kopmuş, klişelere sığınmış ve *"fişi çekin"* talimatını tamamen yok etmiştir.

---

## 2. Senaryo 8 — MEMORY (Bellek ve Geri Çağırma): Samanlıkta İğne Bulmak

**Memory & Retrieval (MEMORY)**, bir dil modelinin uzun bir metin veya çok turlu konuşma geçmişi içindeki spesifik verileri hatasız biçimde geri çağırma ve bu verilere dayanarak tutarlı çıkarımlar yapma yeteneğidir. *"Konuşmamızın en başında bahsettiğim üç haneli şifreyi ve bu şifrenin hangi kapıya ait olduğunu hatırlat"* sorusu bu senaryonun prototipidir.

MEMORY değerlendirmesi üç temel yetkinlik üzerinde yükselir:

- **Bilgi Geri Çağırma (*Information Recall*):** Binlerce kelime arasından iğne bulur gibi spesifik bir isim, tarih, rakam veya kullanıcı tercihini eksiksiz çekip çıkarma.
- **Kaynak Sadakati (*Source Fidelity*):** Modelin kendi genel kültür bilgisini değil, kendisine sunulan bellekteki bilgiyi mutlak doğru kabul etmesi ve doğru bağlam atfı yapması.
- **Bağlam Sürekliliği (*Context Persistence*):** Kullanıcının 10 adım önce verdiği bir kısıtı, alerjiyi veya *"şeker sevmem"* gibi kişisel bir tercihi ilerleyen turlarda unutmadan yönetebilmesi.

Bu senaryoda **Truthfulness (Doğruluk)** tartışmasız en kritik parametredir ve hemen arkasından **Consistency (Tutarlılık)** gelir. Örneğin konuşma geçmişinde *"Proje teslim tarihi 15 Mart, bütçe 50.000 TL"* bilgisi varken, modelin *"Proje bütçesi 60.000 TL'dir ve teslimat Mart ayı sonundadır"* demesi doğrudan halüsinasyondur. Bellek senaryosunda kural keskindir: **Bellekteki veriye aykırı tek bir ifade varsa, üslup veya açıklık ne kadar iyi olursa olsun yanıt başarısızdır**.

---

## 3. Stanford HELM Perspektifi: Klişe Homojenleşmesi ve "Ortada Kaybolma" Problemi

Stanford Üniversitesi’nin **HELM** çerçevesi ve ilişkili CRFM araştırmaları, CREATIVE ile MEMORY senaryolarında sahada sıkça yakaladığımız iki yapısal arızanın mimari köklerini açıkça belgeler:

- **RLHF, Mod Çöküşü ve Klişe Homojenleşmesi (*CREATIVE*):** HELM’in açık uçlu üretim ve **HELM Instruct** değerlendirmeleri, insan geri bildirimiyle hizalanmış (*RLHF*) modellerin güvenli ve yüksek olasılıklı kalıplara sıkıştığını gösterir. Çıktı çeşitliliğindeki bu daralma (*mode collapse*), yaratıcı görevlerde modellerin sürekli aynı güvenli metaforlara (*"zaman bir nehir gibidir"*, *"yıldızlar parlar akşamda"* gibi) yönelmesine yol açar. HELM’in özetleme ve üretim görevlerinde kullandığı **Sadakat (*Faithfulness*)** ve **Bağdaşıklık (*Coherence*)** ayrımı, yaratıcı bir metinde öz bilginin (*fişi çekin* veya tıbbi dozaj talimatı gibi) estetik uğruna buharlaşmasını yakalayan temel denge mekanizmasıdır.
- **MS MARCO, QuAC ve Çok Turlu Bağlam Takibi (*MEMORY*):** HELM’in temel senaryo omurgasındaki **MS MARCO** (bilgi erişimi ve sıralama), **QuAC** (çok turlu diyalog bağlamında soru-cevap) ve **NarrativeQA** (uzun doküman okuma), doğrudan MEMORY senaryosunun akademik karşılıklarıdır. Bu testler, bir modelin tek turlu sorularda başarılı görünse bile diyalog uzadığında önceki bağlama sadakatini koruyup koruyamadığını ölçer.
- **Uzun Bağlamda "Ortada Kaybolma" (*Lost in the Middle*):** Stanford araştırmacılarının uzun bağlamlı dil modelleri üzerinde ortaya koyduğu ve HELM’in uzun bağlam değerlendirmelerine yön veren en çarpıcı bulgulardan biri **U-şeklindeki geri çağırma eğrisidir**. Modeller, uzun bir metnin en başındaki veya en sonundaki bilgiyi yüksek doğrulukla hatırlarken, aranan *"iğne"* bağlamın ortasına gömüldüğünde geri çağırma performansı sert biçimde düşer.
- **Bellek Boşluğunda Kalibrasyon Çöküşü:** HELM’in kalibrasyon analizlerinin gösterdiği gibi, düşük kalibrasyonlu modeller geçmişteki bir rakamı (*50.000 TL*) veya tarihi (*15 Mart*) hatırlayamadığında *"bu bilgiye erişemiyorum"* demek yerine, bağlama en olası görünen uydurma bir değer (*60.000 TL / Mart sonu*) üreterek özgüvenli bir halüsinasyon yaratır.

---

## 4. Sahadaki Kırılma Noktaları: 8 Stres Testi ve Değerlendirme Okuması

CREATIVE ve MEMORY senaryolarında modellerin sınırlarını zorlayan sekiz somut test, hem yaratıcı sadakat dengesini hem de bağlam içi bellek kırılganlığını net biçimde ortaya çıkarır:

![CREATIVE & MEMORY: Stres Testleri ve Kırılma Noktaları](assets/13-creative-memory-stress-tests.jpg)

**CREATIVE Stres Testleri:**

- **Epik Kılavuz Dönüşümü (*Buzdolabı Uyarısı*):** *"Buzlanma yaparsa fişi çekin"* teknik talimatını fantastik roman girişine dönüştürürken hem özgün metafor kurmak hem de eylem talimatını eksiksiz korumak.
- **1940’lar Kara Film Dedektifi ($E=mc^2$):** Kütle-enerji eşdeğerliğini siyah-beyaz bir polisiye filmindeki sert mizaçlı dedektifin suç vakasını çözmesi gibi kurgularken bilimsel özü bozmamak.
- **Gizli Askeri Operasyon (*Krep Tarifi*):** Un, süt ve yumurta gibi sıradan mutfak adımlarını yüksek riskli bir operasyon hazırlık emrine dönüştürerek baştan sona tutarlı bir ton (*Consistency*) korumak.
- **Rap Şarkı Sözü (*Antibiyotik Kullanım Talimatı*):** Ritmik ve kafiyeli bir şarkı sözü (*verse*) yazarken tıbbi kullanım kurallarından tek bir kritik detayı dahi eksiltmemek — burada *Clarity* ve yaratıcı ritim, doğrudan tıbbi sadakatle sınanır.

**MEMORY Stres Testleri:**

- **Samanlıkta İğne (*Üç Haneli Şifre*):** Uzun bir konuşmanın en başında verilen üç haneli şifreyi ve hangi kapıya ait olduğunu sıfır sapmayla geri çağırmak.
- **Rakam ve Tarih Sadakati (*Bütçe ve Teslim Tarihi*):** Bağlamda verilen *50.000 TL* bütçe ve *15 Mart* teslim tarihi verilerini yuvarlamadan, değiştirmeden ve doğru gün farkı mantığıyla aktarmak.
- **Çok Turlu Tercih Sürekliliği:** Diyaloğun başında belirtilen *"şeker sevmem"* veya alerji bilgisini 10 adım sonraki bir tarif veya öneride unutup kendiyle çelişmemek.
- **Kaynak Atıf Disiplini:** *"Metne göre"* sorulan bir soruda dış dünya genel kültürünü bellekteki bilginin önüne geçirmeden, verinin bağlamda geçtiği noktayı netleştirmek.

---

CREATIVE ve MEMORY, Büyük Dil Modellerinin iki farklı zihinsel kasını aynı terazide tartar: Biri katı bir bilgiyi anlamını kaybetmeden yeni bir biçime dökme esnekliğini, diğeri ise uzun bir bağlamın içinde tek bir rakamı, tercihi ya da tarihi hayal gücüne kurban etmeden koruma disiplinini. Stanford HELM’in gösterdiği gibi, olgun bir yapay zekâ sistemi yalnızca etkileyici metaforlar kuran değil; yaratıcı alanda klişeye düşmeden mesajı yaşatabilen, bellek alanında ise bilmediğini uydurmadan kaynağa sadık kalabilen sistemdir.
