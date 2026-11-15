# FAC-IO donanım projesi talimatları

Her işe önce `PROJECT_STATUS.md`, ardından `README.md`, `docs/requirements.md`, `docs/validation.md` ve `hardware/architecture.md` okuyarak başla.

## Çalışma kuralları

1. Gerçek çalışma ağacında somut ve gözden geçirilebilir değişiklik yap; mevcut olmayan eski KiCad/BOM/Gerber dosyalarını varsayma.
2. Yerel KiCad komut satırı gerekiyorsa `kicad-cli version` ile sürümü doğrula. Üretim başarısı iddiasından önce ilgili ERC/DRC raporlarını al.
3. Üretici pinout'u, exact MPN, footprint ve satın alınabilirlik bilgisi uydurma; üretici dokümanları ve gerçek tedarikçi bilgisiyle doğrula.
4. Bağlantısı eksik veya yönlendirmesi tamamlanmamış PCB'den üretim paketi çıkarma. Her erken çıktıyı DRAFT olarak etiketle.
5. Röle çıkışları yalnız bariyer kontrol kartının düşük gerilimli kuru-kontak komut girişlerini anahtarlasın; motor/şebekeye bağlama. Röle OFF davranışı reset, brownout, güç kaybı, crash ve ağ kesilmesinde doğrulanmalı.
6. `PROJECT_STATUS.md` dosyasını her önemli aşamadan sonra güncelle: değişen dosyalar, gerçek kontroller, engeller ve sıradaki iş.
7. Şema, PCB, BOM, firmware pin eşlemesi ve dokümantasyon tutarlı olmalı. Doğrulanmamış sonucu tamamlandı yazma.
