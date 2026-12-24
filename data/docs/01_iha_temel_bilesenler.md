# İnsansız Hava Aracı Temel Bileşenleri

İnsansız hava aracı (İHA), içerisinde insan pilot bulunmadan otonom veya uzaktan kumanda ile uçabilen hava platformudur. Sabit kanatlı ve döner kanatlı platformlar farklı aerodinamik prensipler kullansa da temel alt sistem mimarisi büyük ölçüde ortaktır. Bu belge, bir İHA sistemini oluşturan ana donanım bileşenlerini ve bu bileşenlerin birbirleriyle olan ilişkisini özetler.

## Gövde ve Yapısal Elemanlar

Gövde (airframe), tüm elektronik, mekanik ve faydalı yük bileşenlerini bir arada tutan taşıyıcı yapıdır. Tasarım sürecinde yüksek mukavemet ve düşük ağırlık oranı hedeflenir. Bu nedenle karbon fiber kompozit, cam elyafı, alüminyum alaşımları ve köpük çekirdekli kompozit malzemeler yaygın olarak tercih edilir. Sabit kanatlı araçlarda kanat, kuyruk ve gövde aerodinamik kaldırma ile kararlılık sağlar; döner kanatlı araçlarda ise kollar, merkez plaka ve iniş takımları motor itkisini güvenli biçimde iletir.

## İtki Sistemi

İtki sistemi aracın havalanması, tırmanması ve ileri hareket etmesi için gereken kuvveti üretir. Elektrikli İHA'larda bu sistem genellikle fırçasız doğru akım (BLDC) motorları, elektronik hız kontrolcüleri (ESC) ve pervanelerden oluşur. Motorun KV değeri, birim volt başına yüksüz devir sayısını ifade eder; düşük KV değerine sahip motorlar büyük çaplı pervanelerle yüksek tork ve verim sunarken, yüksek KV değerleri küçük pervanelerle hızlı tepki üretir. ESC birimleri, uçuş kontrolcüsünden gelen PWM veya DShot sinyallerini üç fazlı motor akımına dönüştürür.

## Aviyonik ve Uçuş Kontrol Bilgisayarı

Uçuş kontrolcüsü (FC), aracın beyni olarak görev yapan gömülü bilgisayardır. İçerisinde mikrodenetleyici, ataletsel ölçüm birimi (IMU), barometrik basınç sensörü ve genellikle manyetometre bulunur. IMU bileşeni ivmeölçer ve jiroskop sensörlerini birleştirerek aracın doğrusal ivmelerini ve açısal hızlarını saniyede yüzlerce kez ölçer. Uçuş kontrolcüsü bu ham verileri birleştirip kontrol algoritmalarını çalıştırır ve motor ya da servo çıkışlarına komut gönderir.

## Güç ve Dağıtım Katmanı

Enerji kaynağı çoğunlukla lityum polimer (LiPo) veya lityum iyon (Li-Ion) bataryalardır. Uzun menzilli platformlarda içten yanmalı motor ve jeneratör kombinasyonları da kullanılabilir. Bataryadan gelen yüksek gerilim, güç dağıtım kartı (PDB) üzerinden ESC birimlerine doğrudan aktarılır. Uçuş kontrolcüsü, alıcı, sensörler ve görev bilgisayarı ise voltaj regülatörleri (BEC) aracılığıyla kararlı 5V veya 12V besleme alır. Akım ve gerilim sensörleri tüketilen enerjiyi sürekli izleyerek görev süresinin güvenli biçimde yönetilmesine yardımcı olur.

## Haberleşme ve Görev Bilgisayarı

Kumanda alıcısı pilot komutlarını uçuş kontrolcüsüne iletirken, telemetri modülü uçuş verilerini yer istasyonuna taşır. Otonom görevlerde görüntü işleme, engel tanıma veya yüksek seviyeli rota optimizasyonu için uçuş kontrolcüsüne ek olarak tek kartlı bir görev bilgisayarı (companion computer) sisteme dahil edilebilir. Bu iki birim genellikle UART veya Ethernet üzerinden haberleşir.

## Sistem Entegrasyonu ve Titreşim İzolasyonu

Tüm bileşenlerin elektriksel ve mekanik entegrasyonu uçuş güvenliğini doğrudan belirler. Yüksek akım taşıyan kablolar, pusula ve düşük seviyeli sinyal hatlarından uzak tutulmalıdır. Motor ve pervanelerden kaynaklanan mekanik titreşimler jiroskop ve ivmeölçer ölçümlerinde gürültü oluşturabileceğinden, uçuş kontrolcüsü köpük bant veya elastomer takozlar ile gövdeden izole edilir. Ayrıca her bileşenin ağırlık merkezine olan mesafesi hesaplanarak denge noktası tasarım sınırları içinde tutulur.
