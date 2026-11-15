# FAC-IO başlangıç mimarisi

Durum: **İlk mimari/MPN seçimi yapıldı; entegre şema ve CAD doğrulaması bekliyor. Ayrıntılar `hardware/component-selection-v2.md` içindedir.**

## Sabit bloklar

1. Uygun bir mikrodenetleyici, firmware programlama/recovery erişimiyle.
2. Kablolu Ethernet ve RJ45.
3. İki bağımsız röle sürücüsü ve potansiyelsiz kontak çıkışı.
4. Saha beslemesine göre regülasyon/koruma.
5. Yazılımdan bağımsız, süre sınırı olan röle darbeleri ve reset-safe OFF durumu.

## Seçilen yol

- Bare ESP32-C3FH4X + SPI W5500 + HR911105A MagJack.
- İki Omron G5V-1-DC3 röle ve iki kanallı CD74HC221 donanımsal darbe sınırlayıcı.
- Harici regüleli 12 V DC beslemeden 3,3 V buck; bariyer girişine yalnız galvanik olarak ayrı kuru kontak.
- USB-C sadece programlama/kurtarma içindir; saha kontrolü Ethernet üzerinden yapılır.

Amaç gerekli işlevi güvenli ve güvenilir sağlayan **en düşük toplam üretim maliyetli** tasarımı seçmek. Başlangıç hedefi iki katmanlı PCB'dir; W5500/ESP32 yüksek hızlı hat yerleşimi bunu karşılamazsa katman sayısı maliyet/üretilebilirlikle yeniden değerlendirilir.

Seçim ölçütleri: hedef sipariş adedindeki toplam maliyet (PCB, bileşen, SMT/THT dizgi, özel tedarik ve kargo), stok/tedarikçi kabulü, montaj karmaşıklığı, tasarım riski, güvenlik özellikleri ve firmware geliştirme/portlama eforu. Ucuzluk kuru-kontak izolasyonu, pulse sınırı veya güvenli OFF davranışını zayıflatmamalı. Üreticinin yeni tasarım için önermediği parça seçilmeyecek.

## Kalan doğrulamalar

1. MPN pinleri, üretici footprint'leri, LCSC/JLCPCB parça durumu ve toplam PCBA maliyeti şemaya alınmadan önce doğrulanır.
2. 12 V harici regüleli besleme varsayımı; ters polarite, aşırı gerilim ve akım korumasıyla devreye alınır.
3. DS-TMG420 giriş akımı/gerilimi ve kabul edilen tetik süresi ürün föyünde yoktur. Röle çıkışına gerilim uygulanmaz; ilk ürün testi ve timer ölçümü gerekir.
4. Şema ERC'si geçmeden PCB route edilmez; tüm ağlar bağlanıp DRC ve CAM/gerber kontrolü tamamlanmadan üretim paketi çıkarılmaz.
