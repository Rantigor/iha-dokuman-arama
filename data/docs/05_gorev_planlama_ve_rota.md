# Görev Planlama ve Rota Oluşturma

Görev planlama, bir İHA'nın kalkıştan inişe kadar hangi rotayı izleyeceğini, hangi irtifada uçacağını ve belirli noktalarda hangi eylemleri gerçekleştireceğini önceden tanımlama sürecidir. İyi hazırlanmış bir uçuş planı hem görev verimliliğini artırır hem de enerji tüketimi ile çevresel riskleri kontrol altında tutar.

## Rota Noktaları (Waypoints)

Otonom uçuş planının temel yapı taşı rota noktalarıdır (waypoints). Her rota noktası enlem, boylam, irtifa ve yapılacak eylem bilgisini içerir. İrtifa tanımı üç farklı referansa göre yapılabilir: yer seviyesine göre (AGL), kalkış noktasına göre bağıl (relative altitude) veya deniz seviyesine göre mutlak (AMSL). Engebeli arazide sabit bir irtifa vermek çarpışma riski doğurabileceğinden, sayısal yükseklik modeli (DEM) verisi kullanılarak arazi takip (terrain following) planlaması tercih edilir.

## Dönüş Davranışı ve Kabul Yarıçapı

Bir aracın rota noktasına ne kadar yaklaşınca bir sonraki noktaya yöneleceğini kabul yarıçapı (acceptance radius) belirler. Sabit kanatlı İHA'lar havada duramadığı için hedef noktaların çevresinde belirli bir dönüş yarıçapıyla kavisli geçişler yapar. Döner kanatlı platformlarda ise nokta üzerinde durup yönelme (stop-and-go) veya hız kesmeden yumuşak yay çizerek geçme (spline waypoint) seçenekleri kullanılabilir.

## Görev Desenleri

Görevin amacına göre farklı uçuş desenleri uygulanır:

- **Çim biçme makinesi (Lawnmower / Grid) deseni:** Haritalama, fotogrametri ve geniş alan arama görevlerinde kullanılır. Paralel uçuş hatları boyunca çekilen fotoğrafların birbirleriyle belirli oranda (örneğin %70–80 ön, %60–70 yan) bindirme (overlap) yapması sağlanır.
- **Dairesel yörünge (Loiter / Orbit):** Sabit bir hedefin veya bölgenin sürekli gözlemlenmesi için araç belirlenen merkez ve yarıçap etrafında tur atar.
- **Koridor uçuşu:** Enerji nakil hatları, boru hatları veya yollar gibi doğrusal altyapıların denetiminde hat boyunca dar bir şerit taranır.

## Coğrafi Sınır (Geofence) ve Güvenlik Bölgeleri

Görev planına mutlaka sanal bir sınır olan Geofence eklenir. Geofence, aracın yatay düzlemde aşamayacağı çokgensel veya dairesel bir alanı ve maksimum izin verilen irtifayı tanımlar. Ayrıca yasaklı bölgeler (keep-out zones) tanımlanarak yerleşim alanları, yüksek gerilim direkleri veya havalimanı yaklaşma koridorlarından uzak durulması sağlanır. Araç sınıra yaklaştığında otopilot uyarı verir veya sınırı aşmadan önce geri dönüş ya da bekleme moduna geçer.

## Rüzgâr ve Enerji Hesabı

Rota oluştururken beklenen rüzgâr yönü ve hızı dikkate alınmalıdır. Rüzgâra karşı uçuşta yer hızı düştüğü için aynı mesafeyi katetmek daha fazla enerji ve zaman gerektirir. Genel bir güvenlik kuralı olarak, haritalama hatlarının hakim rüzgâra dik veya dönüşlerin mümkün olduğunca güvenli alanda kalacak şekilde planlanması enerji verimliliğini artırır. Ayrıca iniş yaklaşması daima rüzgâra karşı ayarlanmalıdır.

## Görev Öncesi Doğrulama ve Yükleme

Hazırlanan uçuş planı araca yüklenmeden önce toplam mesafe, tahmini uçuş süresi, arazi profiliyle çakışma (clearance) ve iniş noktasının açıklığı yer kontrol istasyonunda gözden geçirilir. Yedek iniş noktaları (rally points) belirlenerek acil durumlarda aracın kalkış noktasına dönmek zorunda kalmadan en yakın güvenli alana inmesi sağlanır. Plan otopilota yüklendikten sonra geri okuma (readback) yapılarak tüm noktaların eksiksiz aktarıldığı doğrulanır.
