# FAC-IO doğrulama ve üretim kapısı

## Şema/PCB

- Exact üretici parçası, pinout ve footprint üretici dokümanıyla doğrulanmış olmalı.
- KiCad ERC: açıklanamayan hata/uyarı kalmamalı; istisnalar gerekçeli ve raporda görünür olmalı.
- KiCad PCB DRC ve şema-parite: sıfır açık bağlantı ve sıfır açıklanamayan ihlal.
- Ethernet topolojisi ilgili MAC/PHY/denetleyici üreticisinin referans şema ve PCB kurallarına uymalı.
- Kuru kontaklar ile kartın besleme/lojik ağları arasında istenen izolasyon korunmalı.
- Üretici CAM, stackup, delik/slot, BOM ve Pick & Place biçimini yazılı kabul etmeli.

## İlk kart testi

- Akım sınırlı kaynakla besleme açılışı, akım, regüle raylar ve sıcaklık ölçülür.
- Programlama/recovery, Ethernet link/DHCP ve uzun süreli bağlantı denenir.
- Her rölenin COM/NO uçları, açılış/reset/brownout/crash/ağ kesintisi davranışı bariyere bağlamadan ölçülür.
- Darbe süresinin en kötü toleransı hesaplanır ve osiloskopla röle kontağında doğrulanır.
- Yanlış kimlik doğrulama, tekrar/eski komut ve eşzamanlı OPEN/CLOSE talepleri röleyi tetiklememeli.
- İlk kart testleri geçmeden gerçek bariyere bağlantı ve seri üretim onayı verilmez.
