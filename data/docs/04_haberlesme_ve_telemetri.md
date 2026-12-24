# Haberleşme ve Telemetri Sistemleri

İnsansız hava aracı ile yer kontrol istasyonu (YKİ) arasındaki sürekli veri akışı, güvenli operasyonun temel şartıdır. Haberleşme mimarisi genellikle uçuş kontrol komutları, telemetri verileri ve görev faydalı yük görüntüsü için ayrı veya paylaşılan bağlantılardan oluşur.

## Bağlantı Türleri ve Frekans Bantları

İHA operasyonlarında üç ana bağlantı katmanı bulunur:

- **Komuta-Kontrol (RC) hattı:** Pilotun anlık yön ve gaz komutlarını iletir. Düşük gecikme ve yüksek güvenilirlik önceliklidir; sıklıkla 2.4 GHz veya uzun menzil için 868/915 MHz frekans bantları kullanılır.
- **Telemetri hattı:** Aracın konum, irtifa, batarya gerilimi, hız, uçuş modu ve sensör sağlığı gibi verilerini yer istasyonuna aktarır. Ayrıca yer istasyonundan görev rotası ve parametre güncellemeleri göndermek için çift yönlü çalışır.
- **Görüntü aktarımı (Video link):** Analog veya sayısal radyo modülleriyle kameradan alınan canlı görüntüyü iletir. Yüksek bant genişliği gerektirdiğinden çoğunlukla 5.8 GHz bandı veya sayısal COFDM bağlantıları tercih edilir.

## MAVLink Protokolü

Açık kaynaklı otopilot ekosistemlerinde en yaygın kullanılan telemetri protokolü MAVLink (Micro Air Vehicle Link) standardıdır. MAVLink, düşük bant genişlikli radyo hatlarında verimli çalışmak üzere tasarlanmış hafif bir ikili mesajlaşma protokolüdür. Her mesaj paketinde başlık, sıra numarası, sistem ve bileşen kimliği, mesaj türü, veri yükü ve hata kontrol toplamı (checksum) yer alır.

Önemli mesaj türleri arasında belirli aralıklarla yayınlanan sistem durumu (HEARTBEAT), küresel konum (GLOBAL_POSITION_INT), batarya bilgisi (SYS_STATUS) ve yönelim (ATTITUDE) bulunur. MAVLink üzerinden otopilota yeni rota noktası yükleme veya kalkış/iniş komutu gönderme işlemleri onay (ACK) mekanizması ile doğrulanır.

## Menzil, Görüş Hattı ve Zayıflama

Radyo sinyalleri yüksek frekanslarda büyük ölçüde görüş hattı (Line of Sight - LOS) prensibiyle yayılır. Binalar, tepeler ve yoğun bitki örtüsü sinyali zayıflatarak paket kaybına yol açar. Serbest uzay yol kaybı (FSPL) mesafe arttıkça logaritmik olarak büyür. Ayrıca aracın gövdesindeki karbon fiber yüzeyler ve batarya paketleri antenin önünde gölgeleme (shadowing) oluşturabileceğinden anten yerleşimi açık görüş sağlayacak şekilde yapılmalıdır.

Uzun menzilli görevlerde yer istasyonunda yönlü antenler ve anten takip sistemleri (antenna tracker) kullanılarak sinyal-gürültü oranı artırılır. Çok yüksek irtifa veya görüş hattı dışı (BLOS) görevlerde ise hücresel ağ (LTE/5G) ya da uydu haberleşme (SATCOM) bağlantıları yedek veya ana hat olarak sisteme eklenir.

## Girişim ve Bağlantı Sağlığı Takibi

Aynı frekans bandında çalışan kablosuz ağlar, diğer İHA'lar ve endüstriyel cihazlar radyo girişimine (interference) neden olabilir. Bu etkiyi azaltmak için frekans atlamalı yayılı spektrum (FHSS) teknikleri uygulanır. Yer kontrol istasyonunda bağlantı kalitesi sürekli olarak alınan sinyal gücü göstergesi (RSSI), paket kayıp oranı ve gecikme üzerinden izlenir. Belirli bir eşik değerin altına düşüldüğünde ya da belirli süre HEARTBEAT paketi alınamadığında sistem otomatik güvenlik prosedürlerini devreye almaya hazır olmalıdır.

## Veri Güvenliği ve Kimlik Doğrulama

Görev güvenliği açısından telemetri ve komuta hatlarının yetkisiz müdahalelere karşı korunması önem taşır. Modern protokollerde ve radyo modüllerinde şifreleme ile mesaj imzalama (signing) özellikleri desteklenir. İki cihaz arasında paylaşılan gizli anahtar sayesinde sahte komut paketleri uçuş kontrolcüsü tarafından reddedilir.
