# FAC-IO ürün gereksinimleri

## İşlev

- FAC Access/LPR yazılımı karta Ethernet üzerinden OPEN veya CLOSE komutu verebilsin.
- Kartta bu komutlar için iki bağımsız röle çıkışı bulunsun.
- Röle çıkışları potansiyelsiz/kuru kontak olsun; kart beslemesi ve GND'si bariyer komut girişine aktarılmasın.
- Her komut sınırlı süreli darbe üretsin. Darbe süresi kullanıcı isteğiyle sınırsız uzatılamasın.
- Güç açılışında, reset/brownout, firmware crash, ağ kesintisi veya besleme kaybında yeni röle tetiklemesi oluşmasın.
- Kendi PCB'miz, programlama/recovery erişimi ve üretilebilir BOM ile teslim edilsin; ayrı geliştirme kartı kullanılmasın.

## Güvenlik sınırı

- Röle kontakları DS-TMG420 bariyer kontrol kartının `OPEN+ / OPEN-` ve `CLOSE+ / CLOSE-` kontrol çiftlerini potansiyelsiz COM/NO kontakla kapatacak. Bariyer girişine karttan gerilim uygulanmayacak. Hikvision kılavuzu bu kontrol çiftlerini doğruluyor; gerilim/akım sınıfı ve tetik süresi vermiyor.
- Motor, şebeke ve trafik lambası çıkışları kapsam dışıdır.
- DS-TMG420'ın sahadaki revizyonu ve klemens adları gerçek cihaz üzerinde teyit edilecek. Röle kontak değerleri üretici datasheet'iyle, kabul edilen darbe süresi de prototip testiyle doğrulanacak; tetik girişine dış gerilim enjekte edilmeyecek.
- CLOSE kontağı sürekli kapalı kalmamalı; darbe sınırı yazılımdan bağımsız donanımla uygulanıp ölçülecek.

## Tasarım hedefleri

- İlk mimari seçimi: ESP32-C3FH4X bare MCU + SPI W5500 + 10/100 MagJack. Bu karar üretici footprint/pin eşleşmesi, PCBA toplam maliyeti ve ilk kart testleriyle doğrulanana kadar tasarım başlangıç kararıdır.
- Maliyet değerlendirmesi yalnız çıplak MCU fiyatına göre değil PCB, Ethernet, güç, koruma, röle, SMT/THT dizgi, tedarik ve kargoya göre yapılır.
- Katman sayısı ve kart boyutu baştan sabitlenmeyecek; üretilebilirliği koruyarak en düşük toplam maliyeti sağlayan seçenek seçilecek.
- Maliyet karşılaştırması hedef sipariş adedi için PCB, bileşen, SMT/THT dizgi, tedarik ve kargoyu kapsayacak; önceki 5 adet varsayımı zorunlu hedef değildir.
- En düşük maliyet, röle izolasyonu, donanımsal pulse sınırı ve güvenli OFF davranışını bozarak sağlanmayacak.
- Kullanılmayacak özellikler: PoE, Wi-Fi kontrolü, RS232/RS485, bariyer pozisyon geri bildirimi ve motor sürme.
