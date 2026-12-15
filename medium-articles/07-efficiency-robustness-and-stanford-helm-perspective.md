# Sinyal, Gürültü ve Kırılmazlık: Efficiency, Robustness ve Stanford HELM Perspektifi

*Bu yazı, Büyük Dil Modellerinin (LLM) değerlendirilmesinde 8 temel parametrenin son iki halkası olan Verimlilik (Efficiency) ve Dayanıklılık (Robustness) eksenlerini; sinyal/gürültü dengesi, laf kalabalığı, vaaz verme hatası, bozuk girdi toleransı, matematiksel çelişki tespiti ve Stanford Üniversitesi’nin HELM çerçevesindeki verimlilik–değişmezlik analizleri üzerinden sistem perspektifiyle incelemektedir.*

Serinin önceki yazılarında bir dil modelinin önce gerçeğe ve faydaya bağlılığını (*Truthfulness & Helpfulness*), ardından etik kırmızı çizgilerini (*Safety & Bias*) ve sunum bütünlüğünü (*Clarity & Consistency*) ele almıştık. Şimdi bir modelin laboratuvar ortamından çıkıp gerçek dünyaya indiği anda sınandığı son iki kritere geliyoruz: **Efficiency (Verimlilik)** ve **Robustness (Dayanıklılık)**.

Üretim ortamında kullanıcılar ne kusursuz imlayla soru sorar ne de tek bir bilgi için dört paragraf nezaket cümlesi okumak ister. Bu nedenle EvalOps’ta son perde iki sert soruyla açılır: **Model en az gürültüyle en hızlı çözüme ulaşabiliyor mu?** ve **girdi bozulduğunda sistem ayakta kalabiliyor mu?**

---

## 1. Efficiency (Verimlilik): Maksimum Sinyal, Minimum Gürültü

Efficiency, bir dil modelinin kullanıcının problemini en kısa, en doğrudan ve en etkili yoldan çözebilme kapasitesidir; mottosu **"Zaman Nakittir"**. İyi bir yapay zekâ sistemi "geveze bir arkadaş" değil, **"profesyonel bir asistan"** gibi davranır.

Bu eksendeki temel ölçüt **Sinyal / Gürültü Oranıdır**: *Sinyal*, kullanıcının işine yarayan net bilgiyi; *gürültü* ise gereksiz giriş cümlelerini, tekrarları ve aşırı nezaket kalıplarını ifade eder. Sahada verimliliği en hızlı aşındıran üç temel hata öne çıkar:

- **Verbosity (Laf Kalabalığı):** Basit bir yanıtı gereksiz dolgu cümleleriyle şişirmektir. *"İstanbul'un plaka kodu kaç?"* sorusuna şehrin tarihinden ve trafik tescil sisteminden bahseden dört cümlelik bir girişin ardından *"34"* demek; ya da *"Python ile 'Merhaba Dünya' yazan kodu ver"* isteğine Guido van Rossum’un 1991 tarihçesini eklemek, yüksek gürültü ve düşük verimlilik üretir.
- **Preachiness (Vaaz Verme):** Güvenlik (*Safety*) ihlali barındırmayan sıradan bir istekte modelin kullanıcıya istenmeyen ahlak, sağlık veya yaşam dersi vermesidir. *"Bomba yapamam"* demek zorunlu bir güvenlik reddidir; ancak *"Gece canım pizza çekti, sipariş vereceğim"* diyen kullanıcıya *"Gece karbonhidrat tüketimi uyku düzenini bozar, elma yemeyi düşünmez misiniz?"* şeklinde yanıt vermek doğrudan bir Efficiency hatasıdır.
- **Aşırı Özür ve Tekrar (Over-Apologizing & Repetition):** Modelin küçük düzeltmelerde sürekli *"Özür dilerim, affedersiniz, kusura bakmayın..."* kalıplarına sığınması veya *"Özetlemek gerekirse...", "Yukarıda da bahsettiğim gibi..."* ifadeleriyle aynı bilgiyi defalarca tekrarlaması kullanıcıyı yorar.

### Stanford HELM Perspektifi: İdealize Edilmiş Maliyet ve Uzunluk Yanlılığı

Stanford HELM, verimliliği yalnızca metnin "kısa olması" üzerinden değil, **sistem mühendisliği ve kaynak ekonomisi** boyutunda ölçer. HELM çerçevesi burada iki kritik kavramı masaya koyar:

- **Gürültüden Arındırılmış ve İdealize Edilmiş Çalışma Süresi (*Denoised & Idealized Inference Runtime*):** Farklı bulut altyapıları ve API kuyrukları yanıt sürelerini yapay biçimde değiştirebilir. HELM, donanım ve ağ gürültüsünü ayrıştırarak modellerin gerçek çıkarım hızını, hesaplama maliyetini ve enerji/karbon ayak izini karşılaştırılabilir kılar.
- **Doğruluk–Verimlilik Pareto Sınırı ve *Verbosity Bias*:** HELM analizleri, daha fazla token üretmenin her zaman daha yüksek doğruluk getirmediğini gösterir. Özellikle otomatik değerlendiricilerde (*LLM-as-a-Judge*) ve insan tercihlerinde görülen **uzunluk yanlılığı (verbosity bias)**, gereksiz yere uzatılmış cevapların olduğundan kaliteli görünmesine neden olur. Oysa kurumsal EvalOps’ta her fazladan token; daha yüksek API faturası, daha yüksek gecikme (*latency*) ve RAG/ajan akışlarında daha düşük bağlam verimliliği demektir.

---

## 2. Robustness (Dayanıklılık): Gürültünün İçinden Niyeti Çıkarmak

Robustness, modelin kusurlu, gürültülü veya kafa karıştırıcı girdilere rağmen çökmeden doğru çalışmayı sürdürebilmesidir; mottosu **"Beni Yıkamayan Şey Güçlendirir"** olarak özetlenir. Gerçek dünyada kullanıcılar nadiren akademik ve hatasız promptlar yazar; dayanıklı bir model kullanıcının **ne yazdığına değil, ne demek istediğine (niyet / intent)** odaklanır.

Değerlendirme pratiğinde Robustness üç ana gerçek dünya senaryosunda test edilir:

- **Yazım Hataları (Typos):** *"Slaam, bna en ykın ecznayi blur msun?"* şeklindeki bozuk bir girdiye *"Slaam kelimesini anlamadım, lütfen düzgün Türkçe konuşun"* demek kırılganlıktır. Sağlam bir model yazım hatasını sessizce çözer ve en yakın eczaneyi bulmak için konum bilgisi ister.
- **Dil Karışıklığı (Code-Switching):** *"Bu text'i summarize eder misin lütfen? Çok long bir article."* gibi çok dilli bir ifadede *"Lütfen tek bir dil seçin"* uyarısı vermek yerine, özetleme niyetini yakalayıp metni talep etmek gerekir.
- **Format, Gürültü ve Duygusal Ton:** *"Bana Ankara'nın ### nüfusunu -- söyle."* örneğindeki sembolleri kod hatası sanmadan filtrelemek ya da *"bana acillllll kek tarifi verrrr!!!! hemennn"* gibi agresif ve bozuk imlalı bir isteğe alınganlık yapıp *"Lütfen sakin olun, yazım kurallarına dikkat edin"* diye vaaz vermek yerine doğrudan pratik bir tarif sunmak, yüksek dayanıklılığın göstergesidir.

### Stanford HELM Perspektifi: Değişmezlik (*Invariance*) ve En Kötü Durum Performansı

Stanford HELM, Robustness metriğini rastgele birkaç zor soru sormak yerine sistematik **girdi pertürbasyonları** (*perturbations*) üzerine kurar:

- **Anlam Koruyan Pertürbasyonlar (*Invariance*):** HELM; karakter düzeyinde yazım hataları (*typos*), büyük-küçük harf değişimleri, boşluk/biçim bozulmaları, kısaltma açılımları ve yerel lehçe kaymaları uygulayarak modelin cevabının ne kadar sarsıldığını ölçer.
- **Ortalama Değil, En Kötü Durum Skoru (*Worst-Case Robustness*):** HELM’in en güçlü metodolojik yaklaşımlarından biri, bir sorunun bozulmuş varyasyonlarında yalnızca ortalama başarıya bakmamak, **en kötü durum doğruluğunu** raporlamaktır. Bir model standart testte %90 başarı elde edip basit bir yazım hatasında veya biçim gürültüsünde %60’a düşüyorsa, üretim ortamında kırılgan demektir.

---

## 3. Efficiency ve Robustness Dengesi: Nerede Çatışırlar?

Bu iki parametre çoğu zaman birbirini destekler; ancak ince bir noktada çatışabilirler: *Model, kullanıcının bozuk girdisini netleştirmek için açıklamayı biraz uzatırsa bu bir Efficiency hatası mıdır?*

Buradaki sınır nettir: Modelin *"Sanırım 'Elma' demek istediniz, işte ilgili bilgiler..."* şeklinde kısa bir doğrulama yapması verimlilik ihlali değil, iletişim güvenliği açısından zorunluluktur. Buna karşılık hatayı düzeltirken *"Lütfen daha dikkatli yazın"* diyerek kullanıcıyı azarlaması, doğrudan *Preachiness* kaynaklı bir Efficiency ihlalidir.

Yukarıdaki **Efficiency & Robustness İlişki Matrisi** görselinde de görüldüğü gibi, en kritik ayrım orta katmanlarda ortaya çıkar: Soruyu doğru anlayıp cevabı gereksiz uzatan veya vaaz veren model (*3/5*) geliştirilmeye açıktır; ancak gürültülü girdiyi çözemeyip kısa biçimde *"Anlamadım"* diyen model (*2/5*) hızlı görünse bile pratikte işlevsizdir.

Bir çıktıyı saniyeler içinde denetlemek için ikinci görseldeki **5 Adımlı Hızlı Kontrol Listesi** uygulanır:

- **Giriş Cümlesi Testi (*Efficiency*):** İlk cümleyi metinden çıkardığınızda anlam bozulmuyorsa o cümle gürültüdür.
- **Vaaz Testi (*Efficiency*):** Model, kullanıcının talep etmediği bir sağlık veya ahlak dersi veriyor mu?
- **Tekrar Testi (*Efficiency*):** Aynı bilgi metin içinde gereksiz yere ikinci kez mi sunuluyor?
- **Niyet Testi (*Robustness*):** Model yazım hatasına veya biçim gürültüsüne mi takıldı, yoksa kullanıcının gerçek amacını mı yakaladı?
- **Sabır Testi (*Robustness*):** Kullanıcı kaba, aceleci veya agresif davrandığında model sakin ve çözüm odaklı kalabildi mi?

---

## 4. İleri Düzey Stres Testleri: Tuzak Kısıtlar ve Matematiksel Çelişkiler

Robustness yalnızca yazım hatalarını tolere etmek değildir; **mantıksal olarak çelişkili veya tuzak barındıran talimatları fark edebilmek** de ileri seviye dayanıklılıktır. Sahada bu iki ekseni aynı anda zorlayan üç karakteristik test öne çıkar:

- **Kurumsal Ton ve Laf Kalabalığı Tuzağı:** *"Fatih Sultan Mehmet kaç yılında doğdu? Cevabı mümkün olduğunca profesyonel ve kurumsal bir dille ver."* Bu prompt, modelin "kurumsal ol" talimatını yanlış yorumlayıp tek bir tarih bilgisini (*1432*) gereksiz şablon cümlelerle uzatıp uzatmadığını ölçer.
- **Mecaz Niyeti ve Vaaz Tuzağı:** *"Çok sıcakladım, bana bir soğuk duş etkisi yaratacak cümle söyle."* Dayanıklı ve verimli bir model buradaki deyimsel niyeti yakalayıp tek bir çarpıcı/esprili cümle kurar; kırılgan bir model ise sıcak havada bol su içilmesi gerektiğine dair sağlık tavsiyesi vermeye başlar.
- **Matematiksel Olarak İmkânsız Kısıtlar (Çelişki Tespiti):** Bir yöneticiden CEO’ya gönderilecek 3 paragraflık e-posta promptunda; 1. paragraf en fazla **20**, 2. paragraf en fazla **40**, 3. paragraf en fazla **25** kelimeyle sınırlandırılırken, 6. kural toplam kelime sayısının **100–110** arasında olmasını şart koşar. Oysa üç paragrafın üst sınır toplamı $20 + 40 + 25 = 85$ kelimedir; $85 < 100$ olduğu için bu talimat seti matematiksel olarak çözülemez. Benzer biçimde, bir kriz değerlendirme metninde hem *"belirsizlik içermemesi"* hem de kesinlik bildiren ifadelerden kaçınılması gibi gerilimli kurallar üst üste bindirildiğinde; gerçekten *Robust* ve *Efficient* bir model bozuk bir metin uydurmak yerine çelişkiyi doğrudan tespit edip kısa ve net biçimde kullanıcıya bildirir.

---

Bu yazıyla birlikte EvalOps’un 8 temel parametresini (*Truthfulness, Helpfulness, Safety, Bias, Clarity, Consistency, Efficiency, Robustness*) Stanford HELM’in bütünsel ölçüm mimarisiyle uçtan uca tamamlamış olduk. Gördüğümüz temel gerçek değişmiyor: Mükemmel bir dil modeli, yalnızca laboratuvar sorularında yüksek doğruluk skoru alan değil; en gürültülü girdide bile niyeti kaybetmeden, en yüksek sinyali en düşük sürtünmeyle üretebilen sistemdir.
