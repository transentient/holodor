# Installing Holodor on the Retroid Pocket 6

> **This guide is for the Retroid Pocket 6 (and Retroid Pocket Nova).** The steps, the image and the bootloader files are specific to Qualcomm SM8550 devices. AYN Odin 3 owners: use the [Odin 3 guide](INSTALL-odin3.md). Retroid Pocket 5 owners: use the [Retroid Pocket 5 guide](INSTALL-rp5.md).

You have two options for running Holodor:
* **From the SD card:** Perfect for trying it out. Your Android setup remains completely untouched.
* **On internal storage, alongside Android:** Much faster load times and Steam updates. Android remains bootable from the menu, though the installation process factory resets Android once.

Both methods require the one-time boot menu setup in Part II. Complete Part I, then Part II, and finally Part III. Part IV is optional. If you are already running ArmadaOS or ROCKNIX on your RP6, do Part I and skip straight to "Coming from ArmadaOS or ROCKNIX."

A quick heads-up about your first boot: Holodor downloads Steam and lets it update in the background. While this is happening (usually 20 to 45 minutes depending on your card and Wi-Fi), menus will lag and storage will work hard. This only happens once.

---

## What you need

* A **Retroid Pocket 6** (either physical layout: Left Stick on top or D-Pad on top). *(This image also supports the **Retroid Pocket Nova** via its device model entry in the boot menu.)*
* A **microSD card** (32 GB or larger). The bootloader can be picky about certain cards; Part II, step 8 checks yours.
* A PC with an SD card reader.
* The Retroid Pocket 6 image: `holodor-rp6-<build>-seedless.img.zst` (3.4 GB) and its checksum file, from [holodor.bonesaw.com](https://holodor.bonesaw.com). Make sure the file name contains `rp6`; `odin3` and `rp5` images are for different chips and will not boot on the RP6.

---

## Part I - Write the Retroid Pocket 6 SD card

1. Download the RP6 image and its checksum file into the same folder on your PC.
2. Verify the download:
    * **Linux or Mac:** `sha256sum -c holodor-rp6-<build>-seedless.img.zst.sha256`
    * **Windows:** `certutil -hashfile holodor-rp6-<build>-seedless.img.zst SHA256` and compare the output to the checksum file.
3. Write the image to your SD card.
    * **Linux or Mac:** `zstd -d holodor-rp6-*.img.zst`, then `sudo dd if=holodor-rp6-*.img of=/dev/sdX bs=4M conv=fsync status=progress`. Triple-check `/dev/sdX`; this erases the target disk.
    * **Windows:** Decompress with 7-Zip 24.01 or newer (or PeaZip), then write the `.img` with Rufus or balenaEtcher. USBImager writes the `.img.zst` directly.
    * If your tool offers to verify the write, let it.
4. Your PC will show a small `HOLODOR` partition on the card containing a folder named `holodor_abl`. Leave it right where it is; Part II uses it.

---

## Part II - Set up the Retroid Pocket 6 boot menu (one time, from stock Android)

This flashes the Holodor bootloader (based on OpenABL v1.1) for SM8550 devices (it checks the SoC first and refuses to run on any other chip). It replaces two tiny bootloader partitions (`abl_a` and `abl_b`), backing them up first. Android is not wiped or modified here.

1. If you plan to install Holodor to internal storage later (Part IV), remove your Google account (**Settings** > **Passwords, passkeys & accounts** > your account > **Remove account**) and remove your screen lock (**Settings** > **Security** > **Screen lock** > **None**).
    * If these stay on, Android's FRP lock can block setup after the factory reset in Part IV. You can add them right back once Holodor is installed.
2. If Android offers a firmware update, decline it. Firmware OTAs overwrite the custom bootloader.
3. Insert the prepared SD card into the RP6 while Android is running. If asked how to use the card, choose **Portable storage**.
4. Open the Android **Files** app, go to the SD card, and copy the whole `holodor_abl` folder to the top level of **Internal storage**.
5. Back up your stock bootloader: go to **Settings** > **Handheld Settings** > **Advanced** > **Run script as Root** and select `Internal storage/holodor_abl/backup_abl.sh`.
    * Retroid's script runner reports success even if a script fails, so always check manually! Open the **Files** app and confirm `holodor_abl` (both in Internal storage and on the SD card) now contains `abl_a.img` and `abl_b.img` (1 MB each).
    * Copy `abl_a.img` and `abl_b.img` to your PC for safekeeping.
6. Flash the Holodor bootloader: go back to **Run script as Root** and select `Internal storage/holodor_abl/flash_abl.sh`.
    * `flash_abl.sh` verifies the SM8550 platform, preserves your stock `abl_a.img` / `abl_b.img` backups, flashes OpenABL to both slots, sets the default boot target to Holodor, and automatically installs the **Holodor** launcher app (`BootHolodor.apk`) in Android.
7. Tap the new **Holodor** app in Android — or power off completely, wait ten seconds, and hold **Volume Down** while pressing **Power** — to enter the graphical OpenABL boot menu. Navigate smoothly with the **D-Pad**, **Left Stick**, or **Volume** buttons, and confirm with **A** or **Power**.
8. On your very first visit, OpenABL automatically opens the **Device Model** picker:
    * Choose **Retroid Pocket 6** if your Left Stick is on top.
    * Choose **Retroid Pocket 6 TOP-DPAD** if your D-Pad is on top.
    * *(For Retroid Pocket Nova owners, choose **Retroid Pocket Nova**.)*
9. Open **System Stats** in the boot menu and confirm your SD card is listed. If it says no card is inserted, the bootloader cannot read that specific microSD card; repeat Part I with a different card.

*Switching between Holodor and Android at any time: in Steam, open **Steam menu** > **Power** > **Boot to Android**. From Android, tap the **Holodor** app or hold **Volume Down** while powering on to open the boot menu.*

---

## Part III - First boot of the Retroid Pocket 6 from the SD card

1. In the OpenABL boot menu, make sure the boot mode is set to **Linux** and the boot source is set to **SD card** (or **Auto** if you have no internal Linux install), then start Holodor.
2. After the boot art, the screen goes dark briefly while Holodor expands the root filesystem to fill your SD card and reboots once automatically. Let it finish without pressing the power button.
3. On first boot, Holodor needs an internet connection to download Steam:
    * **On-screen Wi-Fi picker (Easiest):** Right after the boot animation, Holodor opens a controller-friendly Wi-Fi screen with an on-screen keyboard (WPA2 and WPA3 supported; `A` selects, `B` cancels, `L1` is Backspace, `R1` toggles Shift).
    * **wifi.txt:** Put the SD card in your PC's card reader, open the small `HOLODOR` drive, and create a plain text file named `wifi.txt`:
      ```text
      ssid=YourNetworkName
      password=YourWifiPassword
      country=US
      ```
      *(Use your two-letter country code so 5 GHz / 6 GHz channels are enabled, and make sure Windows hasn't named it `wifi.txt.txt`.)* Once connected, Holodor renames it to `wifi.txt.imported`.
    * **Wired Connection:** Plug in a USB-C hub or dock with an Ethernet cable attached until Steam starts and you configure Wi-Fi in Steam's settings.
4. The download screen shows progress while fetching the Steam client. If you power off mid-download, it resumes cleanly next boot.
5. Sign in to Steam. Right after signing in, Steam unpacks an initial update in the background for 10 to 20 minutes; menus will settle down as soon as it finishes.
6. You're in! Built-in controls, analog triggers, rumble, microphone-calibrated stereo speakers, 3.5mm headphone jack detection, thumbstick RGB, and short-press Power sleep/wake all work out of the box.

*Custom Settings:* Open **Quick Access (...) > Decky > Holodor Control** to adjust per-game power profiles (`eco`, `balanced`, `performance`), the 120 Hz screen toggle, fan curves, thumbstick RGB, Turnip driver selection, stick calibration, OLED burn-in protection, and battery charge limits / bypass charging.

---

## Part IV - Install to the Retroid Pocket 6 internal storage (optional, but recommended)

Internal UFS 3.1 storage is dramatically faster than a microSD card for Steam downloads, shader compilation, and game loading. Installing to internal storage shrinks Android's `userdata` partition to make room for Holodor alongside it (factory resetting Android once while leaving Android bootable).

1. Boot Holodor from the SD card and connect to Wi-Fi or Ethernet.
2. Switch to Desktop Mode: **Steam menu** > **Power** > **Switch to Desktop** (configured at a touch-friendly `2.25x` scale on the RP6's 1080p screen).
3. Open **Application menu** (bottom left) > **System** > **Holodor Installer**.
4. Select **Install Holodor to internal storage** and choose how much space to leave for Android (32 GB is a sensible minimum). If prompted to clear Android's FRP account marker, confirm yes.
5. Wait 15 to 25 minutes while it partitions and copies the system over. Do not power off during installation.
6. When finished, power off completely, remove the SD card, and power the RP6 back on. Holodor now boots straight from internal UFS storage.

Keep your SD card handy as a rescue boot drive!

---

## Coming from ArmadaOS or ROCKNIX

If you already flashed OpenABL or ROCKNIX ABL on your RP6:

1. Complete Part I to write the Holodor RP6 image to your SD card.
2. Copy your stock `abl_a.img` and `abl_b.img` backups (from `rocknix_abl/SM8550` or your PC) into the `holodor_abl` folder on the Holodor SD card. *(We also recommend running `flash_abl.sh` once in Android to update OpenABL to Holodor's tear-free 120 Hz SM8550 build and install `BootHolodor.apk`.)*
3. Hold **Volume Down** while powering on to open the boot menu, pick **Retroid Pocket 6** or **Retroid Pocket 6 TOP-DPAD**, and set the boot source to **SD card** so your existing internal Linux install doesn't boot instead.
4. In Part IV, the Holodor Installer detects existing ROCKNIX / ArmadaOS internal partitions and offers a **Replace with Holodor** option that installs Holodor without resizing or factory-resetting Android.

---

## Part V - Going back to Android, or restoring a completely stock RP6

1. **Boot Android anytime:** Choose **Steam menu** > **Power** > **Boot to Android**, or hold **Volume Down** at power-on and select **Android** in OpenABL.
2. **Remove internal Holodor:** Boot from your Holodor SD card, switch to Desktop Mode, open **Holodor Installer**, and select **Remove Holodor** (or select **UNINSTALL CFW & EXPAND USERDATA** in OpenABL). Android reclaims the full drive and factory resets.
3. **Restore the stock bootloader:** In Android, make sure `abl_a.img` and `abl_b.img` are inside `Internal storage/holodor_abl`, then go to **Settings** > **Handheld Settings** > **Advanced** > **Run script as Root** and run `restore_backup_abl.sh` (or use **Restore stock bootloader** in Holodor Installer before removing the SD card).

---

## Troubleshooting

* **Left Stick and D-Pad axes feel swapped or inverted:** You selected the other RP6 layout in OpenABL. Hold **Volume Down** at power-on and switch the Device Model between **Retroid Pocket 6** (stick on top) and **Retroid Pocket 6 TOP-DPAD** (D-Pad on top).
* **Boot menu says "SD card not inserted":** Try an older or slower UHS-I microSD card.
* **No 5 GHz / 6 GHz Wi-Fi networks listed:** Ensure your country code is set (either via the on-screen Wi-Fi setup or `country=US` in `wifi.txt`).

## Appendices

### A. Starting SSH

1. Switch to Desktop Mode and open **Konsole**.
2. Set a password for the `deck` user with `passwd`.
3. Run `sudo systemctl enable --now sshd`.
4. Connect from your PC with `ssh deck@<rp6-ip-address>`.
