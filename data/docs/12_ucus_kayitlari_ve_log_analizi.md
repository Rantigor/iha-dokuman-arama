# Uçuş Kayıtları ve Log Analizi

Bir İHA uçuşundan sonra yapılan veri incelemesi, performans sorunlarını teşhis etmenin, arızaların kök nedenini bulmanın ve gelecekteki uçuş güvenliğini artırmanın en etkili yöntemidir. Modern otopilotlar, uçuş boyunca yüzlerce farklı parametreyi yüksek frekansta kaydeder.

## Log Türleri: Dataflash ve Telemetri Kayıtları

Uçuş verileri başlıca iki farklı kaynaktan elde edilir:

- **Yerleşik kayıtlar (Dataflash / Onboard logs):** Doğrudan uçuş kontrolcüsünün SD kartına veya dahili hafızasına yüksek frekansta (25–400 Hz) yazılır. Radyo bağlantısı kopsa bile veri kaybı olmaz. İnce titreşim analizi, PID değerlendirmesi ve sensör arızası teşhisi için esas kaynak Dataflash kayıtlarıdır.
- **Telemetri kayıtları (TLog):** Yer kontrol istasyonuna radyo hattı üzerinden gelen paketlerin kaydedilmesiyle oluşur. Örnekleme hızı daha düşüktür ve bağlantı kesintilerinde boşluklar içerebilir; ancak görev akışını ve yer istasyonu uyarılarını hızlıca gözden geçirmek için kullanışlıdır.

## Temel İnceleme Başlıkları

Sağlıklı bir uçuş logu değerlendirilirken veriler belirli bir sırayla incelenir:

1. **Titreşim analizi:** İvmeölçer kayıtlarında X, Y ve Z eksenlerindeki titreşim seviyeleri kontrol edilir. Aşırı yüksek titreşim değerleri jiroskop gürültüsüne ve EKF'nin konum kestiriminde sapmasına (clipping) yol açar. Frekans spektrumu (FFT) grafikleriyle motor veya pervane kaynaklı rezonans frekansları tespit edilebilir.
2. **Güç ve batarya davranışı:** Uçuş boyunca gerilim eğrisi, akım çekişi ve tüketilen toplam kapasite incelenir. Ani gaz artışlarında aşırı gerilim çökmesi yaşanıp yaşanmadığına ve motorlar arası yük dengesizliğine bakılır.
3. **Sensör ve EKF sağlığı:** GPS uydu sayısı, HDOP değeri, barometre ile GPS irtifa farkı ve pusula hata oranları (compass variance) karşılaştırılır. EKF inovasyon değerlerindeki ani sıçramalar sensör tutarsızlığını veya manyetik girişimi işaret eder.
4. **Kontrol tepkileri:** Hedeflenen (desired) yalpa, yunuslama ve sapma eğrileri ile gerçekleşen (actual) eğriler üst üste bindirilir. Gecikmeli takip, aşırı aşım veya sürekli salınım varsa PID katsayıları ve filtre ayarları yeniden gözden geçirilir.

## Hata Kodları ve Olay Mesajları

Otopilot yazılımları uçuş sırasındaki mod değişikliklerini, failsafe tetiklemelerini, sensör uyarılarını ve kritik sistem mesajlarını zaman damgasıyla birlikte kaydeder. Bir anormallik incelenirken ilk olarak zaman çizelgesi üzerinde hangi olayın diğerinden önce başladığına bakılmalıdır. Örneğin ani bir irtifa kaybı batarya çökmesinden sonra mı yoksa bir motor ESC hatasından sonra mı gerçekleşti sorusunun yanıtı zaman damgalarıyla netleşir.

## Raporlama ve Önleyici Bakım

Her önemli uçuşun ardından log dosyaları tarih, araç kimliği ve görev notuyla arşivlenir. Uçuşlar arasında titreşim seviyelerinin veya ortalama akım çekişinin kademeli olarak artması, henüz arıza vermemiş gevşek bir bağlantının, yıpranan bir motor rulmanının veya dengesini yitirmiş bir pervanenin erken habercisidir. Bu nedenle düzenli log analizi, arıza sonrası incelemenin ötesinde önleyici bakımın temel aracıdır.
