# FAC-IO ilk parça seçimi — 2026-11-14

Durum: **Başlangıç mimarisi ve aday MPN'ler mevcut; tedarik/assembly ve elektriksel doğrulama tamamlanmadı. Şema ERC 0/0; ana 2 katmanlı PCB 13, ayrı 4 katmanlı PCB 7 açık bağlantıda. Üretime gönderilemez.**

## Karar

İki bağımsız, Ethernet kontrollü kuru-kontak OPEN/CLOSE çıkışı için düşük maliyetli 2 katman kart hedefleniyor. Besleme, bariyerin içinden alınmayacak; kart ayrı, regüleli 12 V DC SELV adaptörle çalışacak.

| İşlev | Seçilen parça | Gerekçe / uygulama |
|---|---|---|
| MCU | Espressif **ESP32-C3FH4X**, QFN-32 5×5 mm; LCSC C39731285 | Antenli hazır modül yerine çıplak MCU; 4 MB dahili flash, Ethernet için Wi-Fi kullanılmayacak. 40 MHz kristal, reset/boot, USB programlama ve üretici referans devresindeki pasifler şemaya eklenecek. |
| Ethernet | WIZnet **W5500**, LQFP-48; LCSC C32843 | 10/100 Ethernet denetleyicisi, MCU'ya SPI. WIZnet referans şeması ve güç/analog yerleşim kuralları esas alınacak. |
| RJ45 + manyetik | Hanrun **HR911105A**, LCSC C12074 | 10/100 MagJack; ayrı magnetik modül yerine tek konnektör. Pin/manyetik topolojisi bu MPN'nin veri sayfasından şemaya aktarılacak; başka MagJack ile footprint ortak sayılmayacak. |
| Donanımsal darbe sınırı | TI **CD74HC221M96**, SOIC-16; LCSC C133954 | Tek çiftli monostable ile iki kanala bağımsız, yazılımdan bağımsız darbe süresi sınırı. RESET/power-good ile başlangıçta kapalı tutulacak. RC değeri datasheet tolerans hesabından sonra belirlenecek. |
| Çıkış röleleri | 2× Omron **G5V-1-DC3**, LCSC C397232 | Ayrı, kuru kontaklı SPDT röle; her kanalı ayrı sürülecek. 3 V bobin 3,3 V lojik beslemeden sürülür; MCU pini bobine doğrudan bağlanmaz. |
| Röle sürücüsü | 2× AO3400A N-MOSFET + bobin başına flyback diyodu | GPIO'dan bobin akımını ayırır; timer çıkışı etkin değilken röle bırakır. Gate pull-down donanımsal OFF sağlar. |
| Kart beslemesi | TI **TPS54302DDCR**, 3,3 V buck; regüleli 12 V nominal giriş | Tek 3,3 V rayı MCU, W5500, timer ve 3 V röle bobinlerini besler. Giriş için ters polarite, sigorta/akım sınırı ve TVS koruması şemaya eklenecek. Kart 24 V veya bariyer iç beslemesi için tasarlanmıyor. |
| Programlama | ESP32-C3 dahili USB Serial/JTAG; Amphenol **124019772112A** USB-C servis portu | USB yalnız programlama/kurtarma içindir; saha haberleşmesi Ethernet'tir. USB D+/D− ESD koruması eklenecek. KiCad 10 footprint'i mevcut yerleşimde DRC'yi sıfırladı; üretici land pattern ve tedarik/PCBA fiyatı sipariş öncesi doğrulanacak. |
| Saha bağlantısı | 3,5 mm veya 5,08 mm adımlı klemens; POWER, OPEN, CLOSE ayrı | OPEN/CLOSE röle kontakları kart beslemesinden galvanik olarak ayrı ve gerilimsiz kalır. Terminal adımı gerçek klemens ve kasa ile mekanik kontrol edilecek. |

## Bu seçimin sınırları

- Şemadaki buck kapasitörleri C1/C4/C5 için TDK **C3225X7R1H226M250AC** (22 µF, 50 V, X7R, 1210) eşlendi. Üretici nominal değer ve paketi doğruluyor; etkin kapasite, ripple akımı ve regülatör kararlılığı bu devrede hesaplanıp ölçülmeden onaylı değildir. C2 ve diğer küçük bypass kapasitörlerinin exact MPN'leri ayrıca BOM öncesi seçilecek.
- L1 için yalnız “10 µH shielded” tanımı var; üretici MPN'i, RMS/satürasyon akımı ve DCR seçilmedi. F1, giriş koruması ve ESP32 40 MHz kristal/CL değerleri de üretim BOM'u seviyesinde kesinleşmedi.
- Omron G5V-1 bobini 3 V nominaldir. Şemadaki 3,3 V sürüş, iki bobin aynı anda enerjiliyken regülatör/termal hesabı ve saha davranışıyla doğrulanana kadar prototip hedefidir.

- 12 V harici regüleli adaptör ürün varsayımıdır; karttan bariyere besleme verilmeyecek. Farklı güç girişi ürün kapsamı değildir.
- DS-TMG420 için elimizdeki ürün föyü OPEN/CLOSE komut gruplarını gösteriyor, fakat giriş akımı/gerilimi ve kabul edilen darbe süresini belirtmiyor. Bu yüzden çıkışta yalnız kuru kontak kullanılacak; ilk prototipte bariyer girişinin elektriksel sınırları ve 500 ms hedef darbe doğrulanacak.
- G5V-1 veri sayfasındaki minimum anahtarlanan yük 1 mA / 5 VDC'dir. Bariyer girişi bundan daha düşük akımlı çıkarsa kontak seçimi yeniden doğrulanmalı; bağlantı öncesi ölçüm/test yapılmalı.
- İlk prototip hedef darbe süresi 500 ms; bu bir ürün garantisi değildir. Timer RC değerleri, toleranslarla birlikte hesaplanıp ölçülmeden ve bariyerde denenmeden kesinleşmiş sayılmaz.
- Mevcut KiCad yerleşimindeki ESP32-C3 modül footprint'i artık geçerli değil. Şemaya göre footprint'ler üretici land pattern'iyle yenilenecek; mevcut mekanik taslak Gerber kaynağı değildir.
- Robotistan/LCSC stok ve fiyatları değişkendir. Bu karar tek tedarikçiye kilitlenmez; sipariş öncesi gerçek BOM, stok, PCBA yöntemi ve landed cost kontrolü gerekir. JLCPCB THT/mixed assembly kabulü parça bazında ayrıca kontrol edilecek.

## Üretici kaynakları

- [ESP32-C3FH4X datasheet](https://documentation.espressif.com/esp32-c3_datasheet_en.html), [şematik kontrol listesi](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c3/schematic-checklist.html)
- [W5500 datasheet](https://docs.wiznet.io/Product/Chip/Ethernet/W5500/datasheet), [referans şema](https://docs.wiznet.io/Product/Chip/Ethernet/W5500/ref-schematic)
- [HR911105A üretici ürün sayfası](https://en.hanrun.com/rj45_100/154.html)
- [CD74HC221 TI ürün sayfası](https://www.ti.com/product/CD74HC221), [datasheet](https://www.ti.com/lit/ds/symlink/cd74hc221.pdf)
- [G5V-1 Omron datasheet](https://omronfs.omron.com/en_US/ecb/products/pdf/en-g5v_1.pdf)
- [AO3400A manufacturer datasheet](https://www.aosmd.com/sites/default/files/res/datasheets/AO3400A.pdf)
- [TPS54302 TI ürün sayfası ve datasheet](https://www.ti.com/product/TPS54302)
- [Amphenol 124019772112A üretici sayfası ve çizimi](https://www.amphenol-cs.com/product/124019772112a.html)
- [JLCPCB PCBA: THT ve karma montaj](https://jlcpcb.com/capabilities/pcb-assembly-capabilities)
- [LCSC ESP32-C3FH4X C39731285](https://www.lcsc.com/product-detail/C39731285.html), [W5500 C32843](https://jlcpcb.com/partdetail/WIZNET-W5500/C32843), [HR911105A C12074](https://jlcpcb.com/partdetail/12651-HR911105A/C12074), [G5V-1-DC3 C397232](https://www.lcsc.com/product-detail/C397232.html), [CD74HC221M96 C133954](https://www.lcsc.com/product-detail/C133954.html)

## Kalan uygulama kapıları

1. PCB yerleşim/escape ve bütün ağları tamamla; son KiCad DRC ve şema-netlist/PCB paritesini sıfır açıkla doğrula. Mevcut en iyi 4 katman taslağı U2.1 `ETH_TDN` route edildiğinde 7 açık bağlantıda kaldı; `+3V3A`, `+3V3` ve GND zonları halen açık.
2. Exact MPN-footprint-assembly eşlemesini her BOM satırı için üretici dokümanı ve gerçek tedarikçi kataloğundan doğrula. Başlangıç kodları sipariş edilebilirlik/stock kabulü anlamına gelmez.
3. Buck L/C, giriş sigortası/TVS, DC-bias altındaki etkin kapasite, MCU kristali/CL ve 3.3V timer RC toleranslarını hesapla; mümkün olmayan sınırları ölçüm gereksinimi olarak bırak.
4. PCB üretici stackup/CAM, karma SMT/THT montaj kabiliyeti ve hedef adette toplam maliyet yazılı teyit edilmeden Gerber/BOM/CPL üretime verilmez.
5. İlk prototipte güç/termal ölçümleri, Ethernet, röle OFF/fail-safe, pulse süresi ve DS-TMG420 kuru-kontak testi tamamlanır. Bu fiziksel testler yapılmadan tasarım üretime hazır veya bariyerle doğrulanmış sayılmaz.
