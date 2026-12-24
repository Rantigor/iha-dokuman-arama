# Enerji ve Batarya Yönetimi

Elektrikli İHA sistemlerinde uçuş süresini, menzili ve güvenliği doğrudan belirleyen en kritik kaynak batarya paketidir. Doğru kimya seçimi, deşarj sınırlarına uyulması ve sıcaklık yönetimi hem beklenmedik güç kesintilerini önler hem de batarya ömrünü uzatır.

## Batarya Kimyaları: LiPo ve Li-Ion

İHA'larda en sık kullanılan iki şarj edilebilir kimya lityum polimer (LiPo) ve lityum iyondur (Li-Ion). LiPo hücreler yüksek anlık akım verebildikleri için ani manevra ve yüksek itki gerektiren döner kanatlı platformlarda tercih edilir. Li-Ion hücreler ise daha yüksek enerji yoğunluğuna sahiptir; birim ağırlık başına daha uzun uçuş süresi sunar ancak maksimum sürekli deşarj akımları daha düşüktür. Bu nedenle sabit kanatlı ve uzun menzilli platformlarda Li-Ion paketler yaygın olarak kullanılır.

## Hücre Sayısı, Kapasite ve C-Değeri

Bir batarya paketinin etiketinde yer alan temel parametreler şunlardır:

- **Seri bağlantı (S):** Nominal hücre gerilimi LiPo'da 3.7V, tam dolu gerilim 4.2V seviyesindedir. Örneğin 4S bir paket nominal 14.8V, tam doluyken 16.8V gerilim verir.
- **Kapasite (mAh veya Ah):** Paketin depolayabileceği yük miktarıdır. 5000 mAh değerindeki bir batarya, teorik olarak 5 amper akım altında bir saat çalışabilir.
- **LiPo C-değeri:** Paketin kapasitesine oranla güvenli şekilde verebileceği maksimum deşarj akımını gösterir. Örneğin 5000 mAh (5 Ah) kapasiteli ve 20C değerli bir paket sürekli olarak 100 A akım sağlayabilir. C-değeri yetersiz seçilirse yüksek gazda gerilim çökmesi (voltage sag) ve aşırı ısınma meydana gelir.

## Gerilim Çökmesi ve Güvenli Deşarj Sınırı

Motorlara ani yük bindiğinde bataryanın iç direnci nedeniyle ölçülen gerilim anlık olarak düşer. Buna gerilim çökmesi denir. Uçuş sırasında sadece anlık voltaja değil, toplam harcanan kapasiteye (mAh) ve akım çekişine de bakılmalıdır. LiPo hücreleri yük altında 3.5V, yüksüz durumda ise 3.7V altına indirmemek gerekir; hücrelerin 3.0V altına düşmesi kalıcı kimyasal hasara ve uçuş sırasında ani güç kaybına neden olur. Güvenli operasyon için genellikle toplam kapasitenin en fazla %80'inin kullanılması ve %20 rezerv bırakılması önerilir.

## Sıcaklık ve Saklama Koşulları

Düşük ortam sıcaklıkları bataryanın iç direncini artırır ve kullanılabilir kapasiteyi ciddi biçimde düşürür. Soğuk havalarda uçuş öncesi bataryaların oda sıcaklığına yakın muhafaza edilmesi gerekir. Aşırı sıcak havalarda veya yüksek akımlı uçuş sonrasında ise bataryanın soğumadan şarja takılması güvenlik riski oluşturur.

Uzun süreli saklama sırasında bataryalar tam dolu ya da tam boş bırakılmamalıdır. LiPo hücreler için ideal saklama gerilimi hücre başına yaklaşık 3.80–3.85V (storage mode) seviyesidir. Fiziksel darbe almış, şişmiş, delinmiş veya anormal koku yayan paketler kesinlikle kullanılmamalı ve uygun yangın güvenliği önlemleriyle imha edilmelidir.

## Şarj Güvenliği ve Dengeleme

Batarya paketleri daima balans (dengeleme) modunda şarj edilmelidir. Balans şarjı, seri bağlı tüm hücrelerin aynı gerilim seviyesine ulaşmasını sağlar. Hücreler arasındaki gerilim farkının (cell drift) büyümesi, zayıf hücrenin uçuş sırasında erken boşalmasına yol açar. Standart ve güvenli şarj akımı genellikle 1C değeridir. Şarj işlemi yanmaz yüzey üzerinde veya özel şarj çantalarında (LiPo bag) gözetim altında gerçekleştirilmelidir.
