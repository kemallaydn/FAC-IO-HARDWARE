# FAC-IO Ethernet IO Kartı

Durum: **ERC 0 hata/uyarı. Ana 2 katmanlı PCB DRC 0 kural ihlali / 13 açık; en iyi ayrı 4 katmanlı taslak DRC 0 kural ihlali / 7 açık bağlantı. Üretim paketi hazır değil.**

Ürün hedefi, FAC Access/LPR yazılımından Ethernet üzerinden komut alan ve bariyer OPEN/CLOSE için iki bağımsız kuru-kontak röle darbesi veren kendi PCB'mizdir. Ayrı geliştirme kartı kullanılmayacak; MCU, Ethernet devresi ve röleler nihai karta doğrudan yerleştirilecek.

- Sabit işlevsel gereksinimler: `docs/requirements.md`
- Seçilen mimari ve başlangıç MPN'leri: `hardware/component-selection-v2.md`
- Mimari: `hardware/architecture.md`
- Doğrulama ve üretim kapısı: `docs/validation.md`
- Güncel aşama ve açık engeller: `PROJECT_STATUS.md`
- Yönlendirilmiş PCB taslağı: `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-connected.kicad_pcb`; 2 bakır katman ve GND dolguları var. GND adaları ve `ETH_TDN`, `+3V3A`, `+3V3`, `OPEN_PULSE` hatları hâlâ açık.
- Güncel 3B önizleme: `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-routed-3d.png`; bu görüntüde izler görünür, kart üretim onayı değildir.
- Güncel DRC: `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-connected-drc.txt`; 0 kural ihlali, 13 bağlantısız öğe. `ETH_TDN`, `+3V3A`, `+3V3`, `OPEN_PULSE` ve GND yolları/adaları açık.
- En iyi ayrı 4 katmanlı yönlendirme taslağı: `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-4layer-experiment.kicad_pcb`; U2.1 `ETH_TDN` bağlantısı iç katmanla tamamlandı. KiCad DRC 0 kural ihlali, 7 açık bağlantı. GND zone adaları ile `+3V3A` ve `+3V3` hâlâ açık; üretim kartı değildir. Güncel rapor ve 3B önizleme aynı klasördedir. Üretici stackup/maliyet seçilmedi.
- Seçili parça yerleşimi/3B önizleme: `hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-selected-v1-3d.png` ve kaynak PCB `hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-selected-v1.kicad_pcb` (mekanik taslaktır; şema, net, route yoktur; üretim için kullanılamaz)
- Elektrik şeması taslağı ve PDF: `hardware/schematic-draft/DRAFT-FAC-IO-Ethernet-2relay.kicad_sch` / `hardware/schematic-draft/DRAFT-FAC-IO-Ethernet-2relay.pdf`; KiCad netlist: `hardware/schematic-draft/netlist.xml`; ERC: `hardware/schematic-draft/erc.txt`. CD74HC221 üretici pinout'una göre aktif-yüksek `1Q` pin 13'te OPEN röle darbesini verir; pin 4 `1Q̅` NC'dir. ERC'nin temiz olması PCB bağlantılarının veya üretim uygunluğunun onayı değildir.
- Hikvision kılavuzu bariyer komut girişlerinin `OPEN+/-` ve `CLOSE+/-` olduğunu doğrular; kart bu çiftleri yalnız kuru kontakla kapatır. Kılavuz tetik darbesi ve giriş akım/gerilim değerlerini vermiyor; üretimden önce prototipte test gerekir.
- Buck giriş/çıkış kapasitörleri C1/C4/C5 şema ve PCB'de TDK `C3225X7R1H226M250AC` (22µF, 50V, X7R, 1210) olarak eşlendi. Efektif kapasite ve güç katı hesabı hâlâ üretim kapısıdır.
- Teknik bariyer referansı: `IOKART_KULLANİM_PROTOKOL_TR (1).pdf`

Önceki CAD, firmware, imalat paketleri ve raporlar çalışma ağacından kaldırıldı. Git depo metaverisi tutuluyor; yeni tasarım geçmiş dosyalara dayanmayacak.
