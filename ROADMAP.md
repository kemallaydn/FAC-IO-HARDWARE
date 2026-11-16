# FAC-IO yeni tasarım yol haritası

| Aşama | Durum | Çıkış ölçütü |
|---|---|---|
| 1. İhtiyaç ve bariyer arayüzü | Kısmen doğrulandı | Resmî kılavuzda `OPEN+/-` ve `CLOSE+/-` çiftleri doğrulandı; sahadaki revizyon teyidi ve röle pulse kabul testi prototipte yapılmalı. |
| 2. MCU/Ethernet seçimi | Seçildi, maliyet doğrulaması açık | Taslak: ESP32-C3FH4X + W5500. Tedarik edilebilirlik ve hedef adette toplam PCBA maliyeti karşılaştırılmalı. |
| 3. Entegre şema | Devam ediyor | ERC 0 hata/uyarı. C1/C4/C5 footprint'i exact TDK 1210 MPN ile düzeltildi; DC-bias altında etkin kapasite, buck L/C ve koruma MPN'leri, ESP32 crystal/CL ve 3.3V pulse RC hâlâ doğrulanmalı. |
| 4. PCB tasarımı | Devam ediyor | Ana 2 katmanlı kart 0 kural ihlali / 13 açık; en iyi ayrı 4 katmanlı taslak 0 kural ihlali / 7 açık (`ETH_TDN` route edildi). `+3V3A`, `+3V3` ve GND zone bağlantıları açık. U1/U2 pin kaçışları ile GND fanout/SPI/LED yolları blok oluşturuyor; U1/U2 ve ilgili yerel ağlar blok halinde yeniden route edilmeli. İki seçenek de üretim için tamamlanmadı. |
| 5. Üretim dosyaları | Başlanmadı | Tedarikçi kabul etmiş Gerber, BOM, Pick & Place ve hedef adet için toplam fiyat teklifi. |
| 6. İlk kart | Başlanmadı | Akım sınırlı tezgâh testleri ve ölçülmüş pulse/fail-safe davranışı. |
