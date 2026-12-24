# Navigasyon: GPS, INS ve Kalman Filtresi

Bir İHA'nın otonom uçabilmesi için dünya üzerindeki konumunu, hızını ve yönelimini sürekli ve doğru biçimde bilmesi gerekir. Tek bir sensör tüm koşullarda güvenilir veri üretemediği için modern otopilot sistemleri uydu tabanlı konumlandırma ile ataletsel sensörleri istatistiksel filtrelerle birleştirir.

## Uydu Tabanlı Konumlandırma (GNSS ve RTK)

GPS ve diğer küresel uydu navigasyon sistemleri (GLONASS, Galileo, BeiDou), uydulardan gelen zaman sinyallerini işleyerek mutlak konum ve yer hızı bilgisi sağlar. Standart bir GNSS alıcısı açık alanda genellikle birkaç metre doğruluk sunar; ancak güncelleme hızı göreceli olarak düşüktür (5–25 Hz) ve bina araları ya da yoğun ağaçlık alanlarda çok yollu yansıma (multipath) nedeniyle hata artar.

Daha yüksek hassasiyet gerektiren haritalama ve hassas iniş görevlerinde Gerçek Zamanlı Kinematik (GPS/RTK) teknolojisi kullanılır. RTK sistemi, sabit koordinatı bilinen bir baz istasyonundan düzeltme verileri alarak santimetre seviyesinde konum doğruluğu elde eder.

## Ataletsel Navigasyon Sistemi (INS)

INS, harici bir sinyale ihtiyaç duymadan aracın kendi içindeki ivmeölçer ve jiroskop ölçümlerini kullanarak hareketini hesaplar. Açısal hızların zamana göre integrali alınarak yönelim, ivmelerin integrali alınarak önce hız ve ardından konum bulunur. Bu yöntem çok yüksek güncelleme hızı sunar ve kısa süreli sinyal kesintilerinden etkilenmez. Ancak sensörlerdeki küçük sapmalar (bias) ve gürültüler integral işlemi sırasında sürekli birikerek zamanla ciddi konum kaymasına (drift) yol açar.

## Yardımcı Sensörler

Dikey eksende ivmeölçer ve GPS tek başına yeterince hassas olmayabilir. Barometre, atmosferik basınç değişiminden bağıl irtifa kestirimi sağlar; fakat rüzgâr darbeleri ve sıcaklık değişimleri barometrik ölçümü etkileyebilir. Manyetometre (pusula), Dünya'nın manyetik alanını ölçerek sapma (yaw) açısının zamanla kaymasını engeller. Kapalı alan veya alçak irtifa uçuşlarında ise lazer mesafe ölçer (LiDAR), ultrasonik sensör ve optik akış (optical flow) kamerası ek referans olarak kullanılır.

## Kalman Filtresi ve Sensör Füzyonu

Genişletilmiş Kalman Filtresi (EKF), farklı hızlarda çalışan ve farklı hata karakteristiklerine sahip sensör verilerini birleştirmenin standart yoludur. EKF iki temel aşamalı bir döngüyle çalışır:

1. **Tahmin (Prediction) aşaması:** IMU'dan gelen ivme ve açısal hız verileri kullanarak aracın bir sonraki anlık konumu, hızı ve yönelimi matematiksel hareket modeliyle tahmin edilir.
2. **Güncelleme (Update) aşaması:** GPS, barometre, pusula veya optik akış gibi düşük hızlı ama mutlak referanslı ölçümler geldiğinde, tahmin ile ölçüm arasındaki fark hesaplanır. Her sensörün tanımlı gürültü kovaryans matrisine göre hangi veriye ne kadar güvenileceği belirlenerek durum kestirimi düzeltilir.

## Sinyal Kaybı ve Manyetik Girişim

GNSS sinyalinin zayıfladığı veya karıştırmaya maruz kaldığı ortamlarda otopilot, GPS'ten gelen verinin kovaryans değerini yükseltir veya ölçümü tamamen dışlayarak kısa süre INS ile devam eder. Benzer şekilde yüksek akım hatları veya metal yapılar pusula ölçümünü bozduğunda EKF tutarsızlığı fark ederek hata bayrağı (innovation variance) üretir. Çift antenli GPS/GNSS sistemleri, manyetik bozulmaların yoğun olduğu platformlarda pusula yerine baş açısı referansı sağlayarak navigasyon güvenilirliğini artırır.
