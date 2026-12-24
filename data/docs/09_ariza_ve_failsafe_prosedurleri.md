# Arıza ve Failsafe Prosedürleri

İHA operasyonlarında donanım arızaları, sinyal kesintileri veya çevresel beklenmedik durumlar her zaman oluşabilir. Otopilot yazılımları bu tür senaryolarda insan müdahalesine gerek kalmadan hasarı ve üçüncü şahıs riskini en aza indirmek için otomatik güvenlik (failsafe) prosedürleriyle donatılır.

## Haberleşme Kaybı (RC ve Telemetri Failsafe)

Kumanda alıcısından belirli bir süre (genellikle 1–3 saniye) geçerli sinyal alınamadığında RC failsafe devreye girer. Çoğu sistemde ilk olarak kısa bir bekleme süresi uygulanarak geçici parazitin düzelmesi beklenir. Bağlantı geri gelmezse otopilot tanımlı eylemi başlatır. Bu eylem çoğunlukla eve dönüş (RTL - Return to Launch), güvenli bekleme (Loiter/Hold) veya kontrollü iniş (Land) olarak ayarlanır. Benzer biçimde yer kontrol istasyonundan gelen MAVLink HEARTBEAT paketleri kesildiğinde de telemetri failsafe tetiklenebilir.

## Eve Dönüş (RTL) Mantığı

RTL modu aktif olduğunda araç önce önceden tanımlanmış güvenli dönüş irtifasına tırmanır (veya zaten daha yüksekteyse mevcut irtifasını korur). Ardından kalkış noktasına veya tanımlanmış en yakın yedek iniş noktasına (rally point) doğru yönelir. Noktanın üzerine ulaştığında kısa bir stabilizasyon beklemesi yaparak otomatik iniş prosedürünü yürütür. Dönüş irtifasının çevredeki bina, ağaç ve tepelerden yüksek ayarlanması hayati önem taşır.

## Düşük Batarya Failsafe

Enerji tükenmesini önlemek için genellikle iki kademeli batarya failsafe tanımlanır:

- **Birinci kademe (Uyarı):** Hücre gerilimi veya tüketilen kapasite ilk eşiğe ulaştığında yer istasyonunda sesli/görsel uyarı verilir ve araç genellikle otomatik olarak RTL moduna geçer.
- **İkinci kademe (Kritik):** Gerilim tehlikeli seviyeye indiğinde araç kalkış noktasına yetişemeyeceği varsayılarak bulunduğu yere kontrollü acil iniş (Land) başlatır.

## GPS ve Sensör Arızaları

Uçuş sırasında GPS uydu sayısının kritik eşiğin altına düşmesi veya HDOP değerinin aşırı yükselmesi hâlinde otonom konum tutma ve RTL güvenilirliğini kaybeder. Bu durumda otopilot konum tabanlı moddan yükseklik tutmalı (AltHold) veya manuel stabilizasyon (Stabilize) moduna düşebilir. Pusula hatası (compass variance) tespit edildiğinde ise araç birincil pusuladan yedek pusulaya geçiş yapar; yedek yoksa EKF uyarısı vererek operatör müdahalesi ister.

## Motor ve İtki Kaybı

Dört motorlu (quadcopter) bir araçta bir motor veya ESC arızalandığında kontrol dengesi bozulur ve araç genellikle kendi ekseni etrafında dönmeye başlar. Altı (hexacopter) veya sekiz motorlu (octocopter) platformlarda ise otopilot kalan motorların gücünü yeniden dağıtarak kontrollü iniş yapabilir. Sabit kanatlı araçlarda motor kaybı durumunda kontrol yüzeyleri hâlâ çalışıyorsa araç en uygun süzülme hızını (best glide speed) koruyarak açık alana süzülerek iniş (dead-stick landing) yapmaya çalışır.

## Failsafe Testleri ve Yapılandırma

Failsafe ayarları asla varsayılan değerlere güvenilerek uçuşa bırakılmamalıdır. Uçuş öncesinde pervaneler sökülü hâlde yerde kumanda kapatılarak RC failsafe tetiklemesi ve yer istasyonu uyarıları doğrulanmalıdır. Ayrıca RTL irtifası, Geofence ihlal davranışı ve batarya eşikleri her görev sahasının coğrafi koşullarına göre güncellenmelidir.
