# FAC-IO Ethernet IO Kartı

Durum: **Şema ve yönlendirilmiş PCB taslağı mevcut; ERC 0 hata/uyarı, PCB DRC 0 kural ihlali verdi. PCB'de 6 açık bağlantı kaldığı için üretim paketi hazır değil.**

Ürün hedefi, FAC Access/LPR yazılımından Ethernet üzerinden komut alan ve bariyer OPEN/CLOSE için iki bağımsız kuru-kontak röle darbesi veren kendi PCB'mizdir. Ayrı geliştirme kartı kullanılmayacak; MCU, Ethernet devresi ve röleler nihai karta doğrudan yerleştirilecek.

- Sabit işlevsel gereksinimler: `docs/requirements.md`
- Seçilen mimari ve başlangıç MPN'leri: `hardware/component-selection-v2.md`
- Mimari: `hardware/architecture.md`
- Doğrulama ve üretim kapısı: `docs/validation.md`
- Güncel aşama: `PROJECT_STATUS.md`
- Yönlendirilmiş PCB taslağı: `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-connected.kicad_pcb`; 2 bakır katman ve GND dolguları var. Dört GND ada bağlantısı, `OPEN_REQ` ve TPS54302 `BUCK_EN` bağlantısı açık.
- Güncel 3B önizleme: `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-routed-3d.png`; bu görüntüde izler görünür, kart üretim onayı değildir.
- Güncel DRC: `hardware/pcb-draft/DRAFT-FAC-IO-Ethernet-2relay-connected-drc.txt`; 0 kural ihlali, 6 bağlantısız öğe.
- Seçili parça yerleşimi/3B önizleme: `hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-selected-v1-3d.png` ve kaynak PCB `hardware/mechanical-sizing/DRAFT-FAC-IO-Ethernet-2relay-selected-v1.kicad_pcb` (mekanik taslaktır; şema, net, route yoktur; üretim için kullanılamaz)
- Elektrik şeması taslağı ve PDF: `hardware/schematic-draft/DRAFT-FAC-IO-Ethernet-2relay.kicad_sch` / `hardware/schematic-draft/DRAFT-FAC-IO-Ethernet-2relay.pdf`; KiCad netlist: `hardware/schematic-draft/netlist.xml`; ERC: `hardware/schematic-draft/erc.txt`. ERC'nin temiz olması PCB bağlantılarının veya üretim uygunluğunun onayı değildir.
- Teknik bariyer referansı: `IOKART_KULLANİM_PROTOKOL_TR (1).pdf`

Önceki CAD, firmware, imalat paketleri ve raporlar çalışma ağacından kaldırıldı. Git depo metaverisi tutuluyor; yeni tasarım geçmiş dosyalara dayanmayacak.
