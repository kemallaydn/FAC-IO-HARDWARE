# FAC-IO başlangıç mimarisi

Durum: **Bare ESP32-C3 + W5500 + iki kuru-kontak röleli şema mevcut; ERC 0 hata/uyarı. 2 katmanlı PCB 0 kural ihlali / 13 açık; ayrı 4 katmanlı taslakta `ETH_TDN` route edildi ve DRC 0 kural ihlali / 7 açık kaldı. Üretim paketi hazır değil; `+3V3A`, `+3V3`, GND zone bağlantıları, parça/power/timer ve saha doğrulamaları açık. Güncel kayıt: `PROJECT_STATUS.md`.**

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

1. MPN pinleri, üretici footprint'leri, LCSC/JLCPCB parça durumu ve toplam PCBA maliyeti üretim BOM'u öncesinde doğrulanır.
2. 12 V harici regüleli besleme varsayımı; ters polarite, aşırı gerilim ve akım korumasıyla devreye alınır.
3. Hikvision DS-TMG42X kılavuzu `OPEN+/-` ve `CLOSE+/-` kontrol giriş çiftlerini doğrular; röle bu çiftleri potansiyelsiz COM/NO kontakla kapatır, bariyere harici gerilim verilmez. Kılavuz kontak giriş akımı/gerilimini ve kabul edilen tetik süresini vermediği için röle kontak uygunluğu ve timer süresi ilk prototipte doğrulanmalıdır. Kaynak: [resmî kullanıcı kılavuzu, §2.4.1–2.4.3](https://www.hikvision.com/content/dam/hikvision/en/support/how-to/how-to-document/entrance-and-exit-parking/UD30852B-A_Baseline_DS-TMG42X-Series-Barrier-Gate_User-Manual_V1.0.0_20231011.pdf).
4. Şema ERC'si geçmeden PCB route edilmez; tüm ağlar bağlanıp DRC ve CAM/Gerber kontrolü tamamlanmadan üretim paketi çıkarılmaz. Şema ERC'si temiz; ana PCB'de 13, ayrı 4 katmanlı taslakta 7 açık bağlantı kaldığından bu kapı henüz geçilmedi.
