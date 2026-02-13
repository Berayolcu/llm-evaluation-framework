# Sembolik Yapay Zekâdan Büyük Dil Modellerine: Evrim, Mimari ve Değerlendirme Bilinci
## 1. Yapay Zekanın Hikayesi (1950-Günümüz)Yapay zeka bir soruyla başladı.
"Makineler düşünebilir mi?" 
1950 yılında Alan Turing bu soruyu sorarken Turing Testi'ni denemeyi önerdi. Turing'in önerdiği test, zekâyı içsel bilinç yerine gözlemlenebilir davranış üzerinden değerlendirmeyi varsayıyordu. Eğer bir makine, bir insanla ayırt edilemeyecek şekilde iletişim kurabiliyorsa, ona "zeki" diyebilir miydik? 
Bu yaklaşım, yapay zekânın ilk değerlendirme paradigmasını oluşturdu:
Zekâ = Davranışsal yeterlilik
ELIZA: Anlam mı, taklit mi?
1966'da Joseph Weizenbaum tarafından geliştirilen ELIZA, ilk sohbet robotlarından biriydi. Ancak ELIZA anlamıyordu, kalıp eşleştiriyordu.
Kullanıcı: "Bugün kendimi üzgün hissediyorum."
ELIZA: "Neden üzgünsün?"
Bu empati değil, yapısal tekrardı. Bu durum ilk sezgisel metriklerimizi ortaya çıkarttı. Empati ve anlam derinliği.
Empati: Yanıt insani mi, mekanik mi?
Anlam Derinliği: Cevap yorum içeriyor mu, yoksa tekrar mı ediyor?

Bu sorular günümüzün LLM değerlendirme boyutlarının temelini oluşturuyor.

## 2. Uzman Sistemler Dönemi: Kural Tabanlı Zekâ
1970'lerde geliştirilen MYCIN gibi sistemler IF–THEN kurallarıyla çalışıyordu.
Örneğin: IF ateş > 38°C THEN antibiyotik öner.
Bu sistemler tutarlıydı ancak öğrenemezdi. Bilgi elle yazılırdı.
Değerlendirme kriterleri ise şunlardı:
Bilginin doğruluğu
Kuralların tutarlılığı

Ancak esneklik sınırlıydı.
 Zekâ, eğitilmiyor; yalnızca programlanıyordu.

## 3. Makine Öğrenmesinden Anlam Öğrenmeye
1990'larla birlikte paradigma değişti: Kural yazmak yerine veriden örüntü çıkarmak.
Makine Öğrenmesi (ML): Veri içindeki istatistiksel kalıpları öğrenir.
Derin Öğrenme (DL): Çok katmanlı sinir ağlarıyla soyut temsiller üretir.
Bu dönüşümde Geoffrey Hinton gibi araştırmacılar derin ağları yeniden gündeme taşıdı. 
Büyük Dil Modelleri (LLM) ise yalnızca örüntü değil, anlam ilişkileri öğrenir.
Şöyle özetleyebiliriz:
ML veriyi ölçer.
DL veriyi soyutlar.
LLM anlamı yeniden kurar.

Bu fark, değerlendirme çerçevesini kökten değiştirir.

## 4. Transformer Devrimi ve Attention Mekanizması
2017'de yayımlanan "Attention Is All You Need" makalesi Transformer mimarisini tanıttı. Transformer'ın temel farkı şudur:
Tüm kelimelere aynı anda bakar ve aralarındaki ilişkilere "dikkat skorları" atar.
Örneğin: "Elma yere düştü çünkü rüzgar kuvvetliydi."
Model, "düştü" ile "rüzgar" arasındaki ilişkiyi güçlü, "elma" ile "kuvvetliydi" arasındaki ilişkiyi zayıf görebilir.
Attention şu soruya cevap verir:
"Bu bağlamda neye odaklanmalıyım?"
Dil artık doğrusal bir zincir değil, ilişkisel bir ağdır.

## 5. Tokenizasyon: Görünmeyen Sınır
LLM'ler metni doğrudan anlamaz. Önce tokenlara böler.
Örneğin: "Yapay zekâ geleceği değiştiriyor."
Türkçede şu şekilde parçalanabilir:
["Yapay", "zek", "â", "geleceği", "değiştir", "iyor"]
İngilizce'de aynı yapı genellikle daha az parçalanır.
Bu durumun etkileri:
Daha fazla token → daha yüksek hesaplama maliyeti
Morfolojik zenginlik → daha fazla parçalanma
Parçalanma → anlam kayması riski
Bu nedenle Türkçe gibi eklemeli dillerde model eğitimi çok daha zorludur.

## 6. LLM'ler "Cevap Üretici" Değil, "Anlam Kurucu" Sistemlerdir
Bir LLM, doğru cevabı ezberlemez.
Bir sonraki token'ın olasılığını tahmin eder.
Örneğin: "Bir öğrenci sınavdan düşük not alırsa öğretmen nasıl yaklaşmalıdır?"
Farklı modeller farklı tonlar üretebilir:
Empatik ve destekleyici
Etik ve rehberlik odaklı
Analitik ve yapılandırılmış

Bu farklar şunlardan kaynaklanır:
Eğitim verisi
İnsan geri bildirimi (RLHF)
Güvenlik ayarları
Hizalama stratejileri

Dolayısıyla değerlendirme hiçbir zaman tek boyutlu olamaz.

## 7. Gelecek Perspektifi: Optimizasyon mu, Etik mi?
LLM'ler eğitimden iş dünyasına kadar birçok alanda kullanılıyor.
Temel sorular şunlar:
Yapay zekâ insan zekâsını taklit mi ediyor, tamamlıyor mu?
Verimlilik mi, etik mi daha öncelikli?
Yerli bir LLM geliştirmek mümkün mü?

Bu sorular mühendislikten çok daha fazlasıdır. Bunlar sosyo-teknik tasarım sorularıdır.
Sonuç olarak, yapay zekâ sembolik sistemlerden attention tabanlı mimarilere evrildi.
Bu evrimle birlikte değerlendirme anlayışı da değişti.
Artık mesele yalnızca "doğru cevap" değildir.
Mesele şudur:
Doğruluk
Güvenlik
Denge
Sağlamlık
Açıklık
Bağlam duyarlılığı

Modern yapay zekâ sistemlerinde:
Değerlendirme tek bir skor değildir.
Çok amaçlı bir optimizasyon problemidir.
Ve bu bilinci kazanmak, yapay zekâyı yalnızca kullanan değil, anlayan bireyler olmanın ilk adımıdır.
---

## Open Questions

- Evaluation kültüre göre değişir mi?
- Türkçe tokenizasyon reasoning performansını etkiler mi?
- LLM’lerde etik ve verimlilik nasıl dengelenir?

