# Uçuş Kontrolü ve PID Denetleyicisi

Bir İHA'nın dış etkenlere rağmen dengede kalması, istenen yönelimi koruması ve pilot ya da otopilot komutlarını hassas biçimde izlemesi kapalı çevrim kontrol sistemleriyle sağlanır. Uçuş kontrol yazılımı, sensörlerden gelen anlık durum bilgisini hedef değerle karşılaştırır ve aradaki hatayı sıfırlamak için eyleyicilere komut üretir. Bu alanda en yaygın kullanılan yöntem PID (Oransal-İntegral-Türev) denetleyicisidir.

## Kontrol Çevrimleri ve Eksenler

Üç boyutlu uzayda bir hava aracının yönelimi yalpa (roll), yunuslama (pitch) ve sapma (yaw) eksenleriyle tanımlanır. Uçuş kontrolcüsünde genellikle iç içe geçmiş kaskat kontrol mimarisi bulunur. İç döngü açısal hız (rate) kontrolü yapar ve jiroskop verisini doğrudan kullanır; dış döngü ise açı (attitude) veya konum hatasını hesaplayarak iç döngüye hedef hız komutu üretir. Bu ayrım, aracın hem rüzgâr gibi ani bozuculara hızlı tepki vermesini hem de yumuşak konum geçişleri yapmasını sağlar.

## PID Bileşenlerinin Görevleri

PID denetleyicisi hata sinyalini üç farklı terimle işler:

- **Oransal terim (P):** Anlık hatayla doğrudan orantılı bir düzeltme kuvveti üretir. P katsayısı artırıldığında sistem hedefe daha hızlı yaklaşır; ancak gereğinden yüksek P değeri aracın hedef etrafında sürekli titreşmesine (osilasyon) yol açar.
- **İntegral terim (I):** Hatanın zaman içindeki birikimini hesaplar. Sabit rüzgâr, hafif ağırlık dengesizliği veya motorlar arası verim farkı gibi durumlarda oluşan kalıcı hatayı (steady-state error) ortadan kaldırır. Aşırı büyük I değeri, aşırı doyum (integral windup) nedeniyle geç tepki ve savrulma yaratabilir.
- **Türev terim (D):** Hatanın değişim hızına göre tepki verir ve bir sönümleyici gibi davranır. Ani hareketlerde aşımı (overshoot) azaltarak sistemi kararlılaştırır. Ancak D terimi yüksek frekanslı sensör gürültüsüne karşı çok duyarlıdır; yüksek D değeri motorların aşırı ısınmasına ve titreşimli sese neden olabilir.

## İleri Besleme ve Filtreleme

Pratik uçuş yazılımlarında klasik PID yapısına ek olarak ileri besleme (feedforward) terimi de kullanılır. İleri besleme, hatanın oluşmasını beklemeden pilot komutunun değişim hızına bağlı olarak doğrudan eyleyici çıkışı ekler ve tepki gecikmesini düşürür. Bunun yanında jiroskop verisi, PID döngüsüne girmeden önce alçak geçiren filtre (LPF) ve çentik filtre (notch filter) gibi sayısal filtrelerden geçirilir. Çentik filtreler özellikle motor ve pervane devrinden kaynaklanan belirli frekanslardaki titreşim tepe noktalarını bastırır.

## Ayarlama (Tuning) Yöntemi

PID ayarı yapılırken önce motor, pervane ve gövde mekanik olarak dengelenmelidir. Yazılımsal ayar sürecinde genellikle varsayılan güvenli değerlerle başlanır. İlk adımda P kazancı araç küçük osilasyonlar yapana kadar kademeli olarak artırılır ve bir miktar geri çekilir. Ardından ani komutlara verilen aşımı bastırmak için D kazancı ayarlanır. Son aşamada sabit rüzgârda veya yatay uçuşta konum ve açı kaymasını gidermek üzere I kazancı düzenlenir. Uçuş sonrası motor sıcaklıkları ve log kayıtlarındaki hedef-gerçekleşen eğrileri incelenerek ayar doğrulanır.

## Sabit Kanatlı ve Döner Kanatlı Farkları

Döner kanatlı araçlarda PID çıkışı doğrudan dört veya daha fazla motorun devir farkını değiştirir. Sabit kanatlı platformlarda ise PID denetleyicisi aileron, elevatör ve dümen servolarını sürer. Sabit kanatta hava hızı arttıkça kontrol yüzeylerinin ürettiği moment büyüdüğü için hız bağlı kazanç ölçeklemesi (gain scheduling) uygulanır.
