Holodor bootloader folder for SM8550 / QCS8550 devices (Retroid Pocket 6, Retroid Pocket Nova, AYN Odin 2 family)
(Holodor ABL based on OpenABL v1.1 — source: https://github.com/transentient/OpenABL)

Short setup steps from stock Android:

1. Insert the prepared Holodor SD card into the device in Android.
2. Settings > Handheld Settings > Advanced > Run script as Root > SD card / holodor_abl / flash_abl.sh
   (On AYN Odin 2: Settings > Odin settings > Run script as Root > flash_abl.sh)
   flash_abl.sh automatically backs up your stock abl_a.img and abl_b.img to both
   Internal storage (/sdcard/holodor_abl) and the SD card's holodor_abl folder,
   flashes OpenABL, and installs the "Holodor" app (BootHolodor.apk).
   Verify abl_a.img and abl_b.img (~1 MB each) exist in holodor_abl and save a copy!
3. Tap the "Holodor" app icon in Android (or power off, then hold Volume Down + Power
   to open the graphical OpenABL boot menu).
4. On your very first boot, OpenABL opens the Device Model picker automatically:
   - Navigate with D-Pad Up/Down (or Volume +/-).
   - Select your exact model with D-Pad Right or Power:
     * "Retroid Pocket 6"          (RP6 with Left Stick on top)
     * "Retroid Pocket 6 TOP-DPAD" (RP6 with D-Pad on top)
     * "Retroid Pocket Nova"
     * "AYN Odin 2" / "AYN Odin 2 Mini" / "AYN Odin 2 Portal" / "AYN Thor"
   - Press Power on "Start   Holodor OS".

Switching between Android and Holodor:
- From Android -> Holodor: Tap the "Holodor" app icon (or hold Volume Down + Power).
- From Holodor -> Android: Steam menu > Power > "Boot to Android" (or Desktop tile).

restore_backup_abl.sh puts your saved stock bootloader back.
Do not edit these scripts. The Android script runner executes them one line at a time.
