# Faydalı Yük ve EO/IR Kamera Sistemleri

Faydalı yük (payload), İHA'nın görevini yerine getirmesi için taşıdığı görev ekipmanlarının genel adıdır. Keşif ve gözetleme, haritalama, tarımsal analiz veya altyapı denetimi gibi farklı uygulamalar farklı sensör ve taşıyıcı mekanizma gerektirir.

## EO/IR Kamera Mimarisi

Gözlem ve arama-kurtarma görevlerinde en yaygın faydalı yük türü Elektro-Optik / Kızılötesi (EO/IR) kamera sistemidir. Bu sistem genellikle aynı gövde içinde iki veya daha fazla görüntüleme sensörünü birleştirir:

- **Elektro-Optik (EO) sensör:** Görünür ışık spektrumunda çalışan yüksek çözünürlüklü gündüz kamerasıdır. Renkli görüntü, ince doku ayrıntısı ve genellikle optik yakınlaştırma (zoom) yeteneği sunar.
- **Kızılötesi (IR / Termal) sensör:** Nesnelerin yaydığı termal radyasyonu algılar. Tam karanlıkta, ince siste veya dumanlı ortamlarda insan, araç ve sıcak ekipman gibi ısı kaynaklarını görünür hâle getirir. Endüstriyel denetimlerde ise güneş panellerindeki arızalı hücreleri veya enerji hatlarındaki aşırı ısınan bağlantı noktalarını tespit etmek için kullanılır.

## Gimbal ve Görüntü Stabilizasyonu

İHA'nın uçuş sırasındaki titreşimleri, rüzgâr kaynaklı sarsıntıları ve ani manevraları ham kamera görüntüsünü kullanışsız hâle getirebilir. Bu sorunu çözmek için kameralar çok eksenli (genellikle 2 veya 3 eksenli) motorlu gimbal sistemlerine monte edilir. Gimbal, kendi üzerindeki küçük IMU sensörünü kullanarak aracın yalpa, yunuslama ve sapma hareketlerini ters yönde telafi eder ve görüş hattını hedefte sabit tutar. Buna ek olarak kauçuk sönümleyici toplar (damper) yüksek frekanslı motor titreşimlerini gövde bağlantısında absorbe eder.

## Diğer Yaygın Faydalı Yükler

EO/IR kameraların dışında görev ihtiyacına göre şu faydalı yükler kullanılabilir:

- **Haritalama (Fotogrametri) kameraları:** Genellikle mekanik perdeli (global shutter) lenslerle hareket bulanıklığını önleyerek yüksek doğruluklu ortofoto ve üç boyutlu arazi modeli üretiminde kullanılır.
- **Multispektral ve hiperspektral sensörler:** Bitki örtüsünün yansıttığı yakın kızılötesi (NIR) ve kırmızı kenar bantlarını ölçerek tarımsal verimlilik ve su stresi analizinde (örneğin NDVI indeksi) değerlendirilir.
- **LiDAR tarayıcılar:** Lazer darbelerinin yansıma süresini ölçerek yoğun ağaç örtüsünün altındaki zemin profilini dahi haritalayabilen nokta bulutu üretir.

## Entegrasyon Kısıtları: SWaP

Faydalı yük seçiminde boyut, ağırlık ve güç tüketimi (SWaP - Size, Weight, and Power) dengesi belirleyicidir. Ağır bir kamera daha fazla motor itkisi gerektirerek uçuş süresini kısaltır. Ayrıca faydalı yükün ağırlık merkezine yakın konumlandırılması uçuş kararlılığını korur. Güç hattında oluşan elektriksel gürültü görüntüde yatay çizgilere yol açabileceğinden kamera beslemesi genellikle ayrı bir regülatör ve filtre devresi üzerinden yapılır.

## Hedef Konumlama (Geolocation)

Bazı gelişmiş EO/IR sistemlerde lazer mesafe ölçer (LRF) bulunur. Kameranın bakış açısı, gimbal yönelimi, aracın GPS konumu ve lazerle ölçülen mesafe birleştirilerek görüntülenen hedefin yaklaşık yer koordinatları hesaplanabilir. Bu veriler yer kontrol istasyonunda harita üzerinde anlık olarak işaretlenir.
