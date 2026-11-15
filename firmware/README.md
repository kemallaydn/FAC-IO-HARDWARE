# Firmware başlangıç noktası

Eski ESP32-C3 firmware örneği kaldırıldı. Yeni MCU ve Ethernet mimarisi seçilmeden firmware projesi başlatılmayacak.

Firmware gereksinimleri: kimlik doğrulamalı Ethernet komutu, tekrar/eski komut koruması, OPEN/CLOSE seri çalışması, fiziksel recovery/provisioning ve her durumda röleleri OFF tutan hata davranışı. Kullanılacak SDK, güvenli boot, flash koruma ve güncelleme yaklaşımı seçilen MCU üretici belgeleriyle doğrulanacak.
