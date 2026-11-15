# FAC-IO yeni tasarım yol haritası

| Aşama | Durum | Çıkış ölçütü |
|---|---|---|
| 1. İhtiyaç ve bariyer arayüzü | Devam ediyor | DS-TMG420 saha revizyonu, komut uçları, pulse kabulü ve besleme sınırları ölçülmeli/doğrulanmalı. |
| 2. MCU/Ethernet seçimi | Seçildi, maliyet doğrulaması açık | Taslak: ESP32-C3FH4X + W5500. Tedarik edilebilirlik ve hedef adette toplam PCBA maliyeti karşılaştırılmalı. |
| 3. Entegre şema | Devam ediyor | ERC 0 hata/uyarı; TPS54302 EN bölücü eklendi. Exact parça/footprint, güç/RF kontrolü, zamanlama toleransı ve tasarım incelemesi tamamlanmalı. |
| 4. PCB tasarımı | Devam ediyor | İlk bakır yönlendirme var; DRC 0 kural ihlali fakat 6 açık bağlantı var (4 GND ada, OPEN_REQ, BUCK_EN). Yeniden yerleşim/routing ve elektriksel inceleme gerekli. |
| 5. Üretim dosyaları | Başlanmadı | Tedarikçi kabul etmiş Gerber, BOM, Pick & Place ve hedef adet için toplam fiyat teklifi. |
| 6. İlk kart | Başlanmadı | Akım sınırlı tezgâh testleri ve ölçülmüş pulse/fail-safe davranışı. |
