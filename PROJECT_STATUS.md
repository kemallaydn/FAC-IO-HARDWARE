# Güncel proje durumu — 2026-11-15

## PCB yönlendirme ve gerçek DRC — 2026-11-15

- KiCad CLI sürümü: **10.0.8**. Güncel yönlendirilmiş kart `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-connected.kicad_pcb`; 2 katman, 1 oz varsayımı ve 0,10 mm kural tabanı kullanıyor. Bu kurallar üreticiyle henüz onaylanmadı.
- TPS54302 EN pini için doğrudan +12 V bağlantısı kaldırıldı. `R23=100 kΩ` ve `R24=22 kΩ` bölücüsü eklendi; R23–R24 kolu bağlandı. U4.5 `BUCK_EN` bağlantısı açık kaldı. Şema ERC: **0 hata, 0 uyarı** (`hardware/schematic-draft/erc.txt`).
- Ana PCB DRC: **0 kural ihlali, 6 açık bağlantı, 0 footprint hatası** (`hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-connected-drc.txt`). Açıklar: 4 GND bakır adası; ESP32 `U1.14 OPEN_REQ`–zamanlayıcı `U3.2 OPEN_REQ`; `BUCK_EN` ağında R23/R24 bölücü ile TPS54302 U4.5 arasındaki bağlantı.
- Güncel netlist ile PCB pad-ağ eşleşmesi bağımsız olarak karşılaştırıldı: **257/257 eşleşme, 0 farklılık**. KiCad’in yerleşik `--schematic-parity` denetimi bu şemada netlist alamadı (tam adlandırılmış şema bekliyor); bu nedenle bağımsız pad-ağ karşılaştırması kullanıldı.
- İki GND adasına 0,7/0,3 mm geçiş eklenmesi DRC ile denendi; 4 ada hâlâ açık. C9 ve R13 çevresindeki ek via denemeleri adaları kapatmadı veya mevcut ağlara kısa devre/iz kesişmesi riski oluşturdu; bu denemeler ana karta alınmadı. `OPEN_REQ` ve U4.5 için mevcut yerleşimde temiz yol bulunamadı.
- Güncel netlerle taze DSN dışa aktarıldı ve FreeRouting v2.5.0 yeniden denendi. 11 otomatik yönlendirme geçişinde skor değişmedi; 10 bağlantı öğesi açık kaldığı için bu oturum ana karta aktarılmadı.
- Ek tasarım incelemesi: ESP32-C3 Y1 kristalinin ±10 ppm exact MPN/CL değeri ve yük kapları, XTAL_P seri elemanı; W5500–HR911105A pin/center-tap eşleşmesi ve MDI iz/via kuralları; USB servis D+/D− ESD koruması; TLV803E sabit reset gecikmesi ile RESET_N kapasitörleri; CD74HC221 500 ms RC toleransı henüz kapanmadı. TPS54302 EN bölücüsü düzeltilmiş olsa da kartın giriş dalgalanması/ısıl tasarımı henüz doğrulanmadı.
- Tedarik/BOM exact MPN, üretici land pattern, stok ve THT/SMT dizgi kabulü tamamlanmadı. DS-TMG420 sahadaki komut giriş akımı/gerilimi ve pulse kabul süresi bilinmiyor; ilk prototipte kuru-kontak ve osiloskop testi gerekli.
- Yeşil soldermask ve yönlendirilmiş bakır içeren güncel 3B önizleme: `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-routed-3d.png`.
- **Üretime hazır değil.** DRC'de 6 açık bağlantı var. Exact MPN/footprint doğrulaması, ESP32/W5500 ve güç devresi üretici tasarım incelemesi, bariyer girişinin ölçümü, tedarikçi CAM kabulü ve ilk kart testleri tamamlanmadı. Gerber/BOM/Pick-and-Place üretim paketi çıkarılmadı.
- Sıradaki iş: güç bloğu ve ESP32–zamanlayıcı yerleşimini yeniden düzenleyip kalan 6 bağlantıyı üretilebilir kurallarla çöz; ERC/DRC/netlist paritesini yeniden çalıştır; ardından üretici footprint, BOM/tedarik, CAM ve prototip test kapılarını tamamla.

## Netlist bağlı PCB ve ilk gerçek bakır yönlendirmesi — 2026-11-14

- `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-connected.kicad_pcb`, şemadaki footprint ve netlerle oluşturuldu; FreeRouting oturumundaki bakır yollar karta aktarıldı. PCB artık yalnız parça yerleşimi değildir.
- `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-routed-3d.png`, KiCad 10.0.8 ile üretildi; üst bakır izleri yeşil PCB üzerinde görünür. Bu görüntü görsel ilerleme kanıtıdır, üretim kabulü değildir.
- FreeRouting v2.5.0 (Java 25) oturumu 830 iz/geçit öğesi oluşturdu. Otomatik yönlendirme 26 bağlantı öğesini çözemedi; oturum raporunda GND bağlantıları yanında `W5500_RST_N`, `ETH_CS_N` ve `USB_CC1` açık kaldı.
- KiCad 10.0.8 DRC (`hardware/pcb-draft/connected-drc.txt`): **114 DRC ihlali, 51 bağlantısız pad**. İhlaller 102 iz genişliği kuralı ve 12 bağlantısız/geçersiz geçit içeriyor. İz genişlikleri board kuralıyla henüz uyuşmadığından yönlendirme üretim için kabul edilemez.
- `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-connected.ses` FreeRouting oturum çıktısıdır. Üretim dosyası/Gerber çıkarılmadı.
- Sıradaki iş: net sınıfı ve iz/geçit kurallarını gerçek kart üretim sınırlarıyla eşleştir; yerleşim ve GND düzlemiyle kalan bağlantıları çöz; KiCad DRC ile ihlal ve bağlantısız sayısını sıfırla, şematik pariteyi yeniden denetle. Sonra elektriksel, Ethernet ve üretici CAM incelemesi gerekir.

## Entegre devre şeması ve elektriksel ağlar — 2026-11-14

- `hardware/schematic-draft/DRAFT-FAC-IO-Ethernet-2relay.kicad_sch` oluşturuldu. Şema; korumalı 12 V girişi ve TPS54302 buck, ESP32-C3FH4X, W5500 ve HR911105A Ethernet, USB-C servis, CD74HC221 ile iki bağımsız darbe kanalı, MOSFET röle sürücüleri ve OPEN/CLOSE kuru-kontak çıkışlarını içeriyor. Bileşen pinleri KiCad net adlarıyla bağlandı; 74 bileşen ve 90 elektriksel ağ içeren netlist üretildi.
- Önemli ağların bağlantısı ayrıca denetlendi: besleme, ESP32↔W5500 SPI, W5500↔MagJack MDI, iki zamanlayıcı çıkışı ve röle COM/NO ağlarında 16/16 kontrol geçti. HR911105A merkez uçları ve RX eşleme ağı WIZnet referans devresine göre ayrıldı.
- Yerel KiCad CLI 10.0.8: şema ERC **0 ihlal** (`hardware/schematic-draft/erc.txt`); KiCad XML netlist dışa aktarımı başarılı (`hardware/schematic-draft/netlist.xml`); PDF önizlemesi `hardware/schematic-draft/DRAFT-FAC-IO-Ethernet-2relay.pdf`.
- Netlist'teki atanmış footprint adları kurulu KiCad kütüphanelerinde bulundu; U5 supervisor için footprint atanmadı. Kütüphane eşleşmesi exact üretici land pattern/mekanik onay yerine geçmez.
- Şema **taslak** durumundadır. U5 reset supervisor için exact MPN/footprint yok; bazı güç, kristal ve darbe RC değerleri başlangıç değeridir. ESP32 RF girişi kullanılmayan Wi-Fi için şimdilik boş bırakıldı ve üretici şema kontrolüne göre çözülmeli. Bariyerin OPEN/CLOSE elektriksel arayüzü ve 500 ms darbe kabulü gerçek cihaz üzerinde doğrulanmadı.
- Mevcut seçili PCB bu şemaya henüz eşlenmedi: PCB’de şemadaki bütün footprint’ler ve gerçek netler yok, route yapılmadı. Bu nedenle bu şema ERC’si PCB DRC/parite veya üretim onayı anlamına gelmez; Gerber/BOM/Pick-and-Place üretim paketi hazırlanmadı.
- Sıradaki iş: supervisor ve destek devrelerinin exact parçalarını seçmek; ESP32-C3 RF/oscillator ve güç tasarımını üretici checklist’leriyle kapatmak; şemayı gözden geçirip netlist’i PCB’ye aktarmak, tüm elemanları yerleştirip yönlendirmek ve DRC/parite çalıştırmak.

## Mimari / parça kararı — 2026-11-14

- İlk ürün mimarisi seçildi ve `hardware/component-selection-v2.md` dosyasına işlendi: ESP32-C3FH4X bare MCU + W5500 + HR911105A MagJack, iki G5V-1-DC3 kuru-kontak röle, CD74HC221 iki kanallı donanımsal darbe sınırı, TPS54302 ile regüleli harici 12 V girişten 3,3 V besleme ve USB-C programlama portu.
- Bu MPN'ler tasarım başlangıç kararıdır; şema taslağı artık mevcut olsa da tüm footprint'ler, koruma, timer toleransı ve JLCPCB tedarik/PCBA uyumu nihai olarak doğrulanmadı. Henüz sipariş/üretim listesi değildir.
- İlk ürün varsayımı: 12 V regüleli harici SELV adaptör. Bariyerden besleme alma veya 24 V doğrudan giriş kapsam dışı.
- Hikvision DS-TMG420 ürün föyü OPEN/CLOSE gruplarını listeliyor ancak bu girişlerin akım/gerilim ve pulse kabul süresini vermiyor. G5V-1 minimum yükü 1 mA/5 VDC; ilk prototipte bariyer girişi ölçülüp kuru kontakla doğrulanmalı. Timer için 500 ms yalnız test hedefidir.
- Yapılan düzenleme: `hardware/component-selection-v2.md` eklendi, `hardware/architecture.md` seçilen yola göre güncellendi. Bu önceki mimari karar kilometre taşıdır; şema ilerlemesi üstteki güncel kayıttadır.
- Bu karar sonrası şema/netlist oluşturuldu; henüz sipariş/üretim listesi değildir.

Sıfırdan başlangıç yapıldı. Eski Mini V1/Lite V2/V3 KiCad dosyaları, firmware örneği, Gerber/BOM/CPL paketleri, test çıktıları ve eski mimari/tedarik notları çalışma ağacından silindi. Bariyer kullanım protokolü PDF'si ürün gereksinimi kaynağı olarak tutuldu. Git depo metaverisi değiştirilmedi.

## Yeni başlangıçtaki kapsam (güncel durum üstte)

- Ürün kapsamı: Ethernet üzerinden komut, iki röleli kuru kontak OPEN/CLOSE, güvenli sınırlı darbe, kendi PCB'miz.
- Kart katman sayısı ve MCU sabit hedef değil; güvenli işlevi koruyarak hedef adet için en düşük toplam üretim maliyeti seçilecek.
- MCU/Ethernet mimarisi seçildi; ilk entegre şema ve netlist üstteki güncel kilometre taşında kayıtlıdır.
- 12 V harici besleme ürün varsayımıdır; giriş koruması şemada taslak olarak yer alır, gerçek adaptör ve güç termal hesabı henüz doğrulanmadı. DS-TMG420 kontrol kartının elektriksel komut giriş değerleri doğrulanmadı.
- Üretim BOM, Gerber ve Pick & Place bulunmuyor.

## Sonraki iş

Supervisor ve kritik footprint/pin eşleşmelerini kapat; şemayı teknik incelemeden sonra PCB'ye eşle, route et ve DRC/pariteyi tamamla.

## Seçili parça yerleşimi / 3B önizleme — 2026-11-14

- Yeni `hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-selected-v1.kicad_pcb` seçilen mimariye göre oluşturuldu: ESP32-C3FH4X QFN32, W5500 LQFP48, HR911105A MagJack footprint'i, CD74HC221M96, TPS54302, iki AO3400A sürücüsü, iki Omron G5V-1 ve servis/field konektörleri.
- `hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-selected-v1-3d.png` yeşil soldermask ile KiCad 10.0.8 CLI'dan üretildi. HR911105A için kurulu KiCad'de üretici 3B modeli bulunmadığı için geçici genel RJ45 gövde modeli kullanıldı; gövde şekli/konumu gerçek Hanrun modeli olarak kabul edilmemeli.
- İlk GCT USB4105 USB-C footprint'i 12 DRC ihlali üretti. Üretici footprint geometrisi korunarak USB-C, DRC'yi sıfırlayan Amphenol 124019772112A footprint'iyle değiştirildi; MPN seçimi `hardware/component-selection-v2.md` ile eşleştirildi.
- Güncel KiCad 10.0.8 DRC raporu `hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-selected-v1-drc.txt`: **0 ihlal, 0 unconnected, 0 footprint error**. Bu kart hâlâ şema/netlist/route içermeyen mekanik taslaktır; 0 unconnected sonucu elektriksel doğruluk kanıtı değildir. 3B görünümde eksik kalan J2-J4 klemenslerine aynı 5,08 mm adımlı Phoenix modeli, J5 USB-C'ye Amphenol'ün benzer 12401610E4-2A modeli bağlandı; J1'de de genel RJ45 modeli var. Gövdeler görünür ve yerleşim sunumu tamamlandı, ancak bu ikameler exact MPN mekanik doğrulaması değildir.
- 2026-11-14 3B görünüm düzeltmesi: kart dosyasındaki bulunmayan RND/USB-C model yolları mevcut KiCad modelleriyle değiştirildi; `kicad-cli pcb render --quality high --preset follow_pcb_editor --perspective --floor` başarıyla çalıştı ve PNG yenilendi. PCB footprint/pad/iz geometrisi değişmedi; bu değişiklik DRC veya elektriksel doğruluk kanıtı olarak kullanılmamalı.
- Bu aşamada yalnız footprint yerleşimi yapılmıştır: **şema/net yok, bakır route yok, bağlantı eşliği yok, üretim onayı yok**.
- Bir sonraki iş: Amphenol land pattern ve montaj/tedarik uyumunu doğrula; özel ESP32-C3FH4X ve CD74HC221 sembollerini üretici belgelerine göre ekle; W5500 ve TPS54302 referans devreleriyle tam şemayı oluştur; sonra ERC.

## Mekanik boyut taslağı — 2026-11-14

- `hardware/mechanical-sizing/DRAFT-outline-80x60mm.kicad_pcb` tek çalışma zarfı olarak seçildi. Yalnız Edge.Cuts kart sınırı içerir; bileşen, montaj deliği, pad ve bakır izi yerleşimi yoktur.
- 80×60 mm, Ethernet RJ45, iki röle, besleme ve klemens yerleşimini değerlendirmek için geçici başlangıç ölçüsüdür; seçilmiş gerçek footprint’lerle doğrulanmadı.
- Yerel KiCad CLI 10.0.8 ile PCB DRC/parse kontrolü çalıştırıldı: 0 ihlal, 0 bağlantısız pad. Boş kartta ERC uygulanamaz; bu sonuç elektronik tasarım veya üretim onayı değildir.
- Sıradaki adım gerçek parça/footprint ve klemens yönlerini seçip bu tek kart zarfında yerleşimi doğrulamak; gerekirse ölçüyü güncellemektir.

## Yerleşim taslağı — 2026-11-14

- `hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-placement.kicad_pcb` oluşturuldu: 112×92 mm, 2 katmanlı kart sınırı ve 16 aday footprint içeriyor (W5500, ESP32-C3-WROOM-02, Wurth 7499010001A MagJack footprint'i, 2 Omron G5V-1 röle footprint'i, 2 pulse-limiter IC footprint'i, güç/OPEN/CLOSE klemensleri, RESET/BOOT ve 4 montaj deliği).
- `hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-placement.png` KiCad 3D önizlemesi alındı. Bu görsel yalnız mekanik yerleşim taslağıdır; footprint adaylarının exact MPN ve üretici land pattern eşleşmesi henüz onaylanmadı.
- KiCad CLI 10.0.8 DRC: 12 hata, 0 bağlantısız pad raporlandı. Hatalar ESP32-C3-WROOM-02 footprint'inin on iki 0,20 mm delik pad'inin varsayılan 0,30 mm minimum delik kuralını aşmamasından kaynaklanıyor. Üretici kart üretim limitiyle eşleştirilmeden bu kural gevşetilmedi.
- Bu kartta henüz şema/netlist, elektriksel ağlar, bakır yönlendirme, güç/regülatör parçaları veya Gerber bulunmuyor. DRC'deki 0 bağlantısız pad sonucu kartın elektriksel olarak tamam olduğu anlamına gelmez.
- **Üretime hazır değil; Robotistan/JLCPCB'ye yüklenmemeli.** Bariyer giriş gerilimi/pulse kabulü, besleme aralığı ve kesin parça seçimi doğrulanmalı; entegre şema kurulup ERC, ardından tüm route ve DRC/parite geçilmelidir.
- Sonraki iş: seçilen mimarinin şema bağlantılarını ve exact parçalarını üretici datasheet'leriyle doğrulamak; özellikle ESP modül footprint'ini üretici land pattern'iyle çözmek; sonra şema/netlist ile PCB'yi bütünlemek.
- Kullanıcı önizlemesindeki üst üste binen parça açıklamaları temizlendi; `DRAFT-FAC-IO-Ethernet-2relay-placement-v2.kicad_pcb` ve 3D önizlemesi oluşturuldu. DRC sonucu değişmedi (12 delik kuralı hatası); yalnızca açıklama yazıları/görünürlük düzeltildi.

## İşlev bloklarına göre yeniden yerleşim — 2026-11-14

- Yeni `hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-layout-v4.kicad_pcb` 108×92 mm ölçüsünde hazırlandı. Yerleşim akışı soldan sağa Ethernet/RJ45 → ESP32-C3 ve W5500 → OPEN/CLOSE darbe blokları → röleler → OPEN/CLOSE kuru kontak klemensleri şeklinde düzenlendi. Güç girişi ve RESET/BOOT alt kenarda toplandı; dört M3 montaj deliği köşelere alındı.
- Ön/3B görünüm için `hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-layout-v4.png` üretildi. Kart üzerindeki yazılar teknik referansları (ESP32-C3, W5500, RESET/BOOT) ve sahada bağlantı işlevlerini (ETHERNET/RJ45, DC POWER IN, OPEN/CLOSE CONTACT) birlikte gösteriyor. Röle ve darbe sınırlama etiketleri kanalları ayırt ediyor.
- KiCad CLI DRC `--severity-all`: **12 hata, 0 uyarı, 0 bağlantısız pad**. Tüm 12 hata ESP32-C3-WROOM-02 için kullanılan genel KiCad footprint'indeki 0,20 mm deliklere ait; 0,30 mm kart kuralıyla uyuşmuyor. Üretici land pattern'i doğrulanmadan kural gevşetilmedi. Çakışan parça avlusu ve ipek yazı ihlalleri bu yerleşim sürümünde giderildi.
- **Bu hâlâ yalnız mekanik yerleşim çalışmasıdır.** Şema/netlist, gerçek bağlantılar, bakır yollar, besleme devresi, seçilmiş darbe entegresi ve üretici tarafından doğrulanmış parça-footprint eşleşmeleri yoktur. DRC'de 0 bağlantısız pad görülmesi ağsız taslakta elektriksel doğruluk kanıtı değildir; Gerber/BOM/CPL çıkarılmayacak ve üretime gönderilmeyecek.
- Sonraki iş: ESP32 modülünün üretici land pattern'iyle eşleşen footprint'i çözmek; exact parça ve güç mimarisini doğrulayıp entegre şema/netlist oluşturmak. Ardından gerçek ağlarla yerleşim, routing, ERC/DRC ve CAM doğrulaması yapılmalı.
