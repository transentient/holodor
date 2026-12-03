# Holodor

**A SteamOS Linux distro for Snapdragon handhelds.**

[![Odin 3 release](https://img.shields.io/github/v/release/transentient/holodor?filter=!release-rp*&label=Odin%203)](https://github.com/transentient/holodor/releases)
[![RP6 release](https://img.shields.io/github/v/release/transentient/holodor?filter=release-rp6-*&label=Retroid%20Pocket%206)](https://github.com/transentient/holodor/releases?q=rp6)
[![RP5 release](https://img.shields.io/github/v/release/transentient/holodor?filter=release-rp5-*&label=Retroid%20Pocket%205)](https://github.com/transentient/holodor/releases?q=rp5)

## Download

Pick your device at **[holodor.bonesaw.com](https://holodor.bonesaw.com)**. Each one has its own image and install guide:

| Device | Install guide | What runs well |
|---|---|---|
| AYN Odin 3 | [INSTALL-odin3.md](INSTALL-odin3.md) | [games tested](docs/games-odin3.md) |
| Retroid Pocket 6 | [INSTALL-rp6.md](INSTALL-rp6.md) | [games tested](docs/games-rp6.md) |
| Retroid Pocket Nova | [INSTALL-rp6.md](INSTALL-rp6.md) | [games tested](docs/games-rpnova.md) |
| Retroid Pocket 5 | [INSTALL-rp5.md](INSTALL-rp5.md) | [games tested](docs/games-rp5.md) |

Holodor takes Valve's Holo Core (the official ARM64 SteamOS userland) and mashes it up with the ROCKNIX mainline kernel so it actually runs on Qualcomm chips. It boots straight into Steam Big Picture, leaving your Android partition intact. The build system is set up to add more Snapdragon devices later.

*The name: Holo Core + Odin + that one big guy who held the door.*

**The first hour is going to be janky.** Holodor doesn't pack the Steam client in the image. On the very first boot, it downloads Steam, and as soon as you log in, Steam immediately updates itself again. While that's happening, menus will lag, button inputs will feel ignored, and your storage will grind (especially if you're running off an SD card). Don't panic. It only does this once.

## Isn't ArmadaOS like, **THE** SteamOS for Odin 3 and other android handhelds?

Yeah, [ArmadaOS](https://armadaos.dev/) is great. They have a solid team, support a bunch of devices, and have been shipping for months. If you want the most stable, mature option, go install Armada.

Holodor exists because I wanted to see how close I could get to the real SteamOS, using Valve's actual Holo Core packages on an Arch Linux base instead of rebuilding on Fedora. Honestly? The end user experience isn't massively different. Holodor isn't magically faster. Both use the ROCKNIX kernel and a similar graphics stack. When one project fixes a bug, the other usually ports it over. Open source at work. There is a breakdown of what is different in [docs/armada-comparison-2026-09-13.md](docs/armada-comparison-2026-09-13.md).

## About the use of generative AI coding tools

I made extensive use of Claude and Gemini to get this project done. There are a lot of people with very ill opinions of LLM tools and if that's you, I completely get it, go in peace. 

If you want to know my thoughts on generative AI, here you go:

- Nobody asked for AI, but it's here to stay. Very much so in software development and systems configuration. It's good at this stuff. Moreover, it has terrifying capabilities in terms of cybersecurity and there will always, forevermore, be an arms race between white and black hat actors to keep systems and networks safe. Therefore - we all need to deal with the fact that we live in a world where Pandora's Box has been opened.
- People should not use AI as a replacement for creativity or thought. I tend to think that people will develop an aversion to slop when it intrudes in areas of life where they want to experience connection with other humans such as music, literature, art, journalism, etc. We're all already tired of seeing the sloptoks and AI clickbait on youtube. But really, people should stop making the choice to use generative AI in fields where it has no business.
- To repeat myself, nobody asked for AI. But, I think it was probably inevitable (e.g. decades of people clicking I Accept on unread EULAs that signed the rights of their data away, billionaires being the kind of people they are, etc) and it is simply not going away. Here's a terrifying truth: it's a wealth reactor that doesn't need paying subscribers to keep running. Voting with your dollars is pointless. If you want change, get active. Vote. Choose candidates who are willing to reign in the industry and it's economic and ecological impacts. Getting organized and getting active is vastly more effective than trying to vote with your dollars. 

I have extensively dogfooded and iterated through Holodor with my own devices. I have gone over and re-written most of this documentation, though the code is festooned with comments in Claudish. I hired a human artist to do the pixel art, the very reliable and talented SSalmon. I sincerely hope this is okay with you.

## About the pixel art

I thought it would be neat to have some boot image and a little animation for Holodor. I didn't really want it to be AI slop, though, and interesting true story, Claude discouraged me from asking it to generate the art ("I could do it for you, but that would just be slop. Art is something humans are optimized for, so if your skills aren't up to it, you should commission an artist to do the work for you.")

I found s.salmon on /r/pixelart. It was a great experience working with them! They were extremely professional and prompt, and did excellent work! https://ssalmon-px.carrd.co/

## What Works

| Feature | Status |
|---|---|
| Steam Big Picture (Valve's native ARM64 client) | ✅ Boots directly |
| x86/x86-64 Windows games (FEX + Proton + DXVK) | ✅ Supported |
| Controls (buttons, sticks, paddles, deadzones) | ✅ Configured out of the box |
| Rumble / haptics | ✅ Functional in-game |
| Thumbstick RGB (Odin 3, RP6, RP5) | ✅ Functional |
| Audio: speakers and headphone jack | ✅ Supported, microphone-calibrated |
| Wi-Fi (with first-boot controller picker & post-sleep self-healing) | ✅ Supported |
| Suspend/resume | ✅ Works reliably, even in-game; standby drain under 0.5%/hr |
| Screen refresh: 60 Hz by default, 120 Hz per game | ✅ Follows the frame limit |
| Power profiles, fan curves, Turnip switcher, per-game tweaks | ✅ Holodor Control in Quick Access |
| 1-tap OS switching (`Boot to Android` in Steam + `BootHolodor.apk`) | ✅ Supported |
| On-screen keyboard in Desktop Mode | ✅ Icon on the panel |
| Updates | ✅ Through Steam's Settings, or `pacman -Syu` |
| Battery charge limit & bypass charging | ✅ Holodor Control in Quick Access |
| Optional install to internal storage | ✅ Supported (keeps Android, but factory resets it once) |

## Current Limitations

- Heavy 3D games are demanding. Odin 3: modern AAA titles around **25-45 fps**, while indie, 2D, and AA 3D games run great. Retroid Pocket 6: 2D, indie, and older/AA 3D games (*Dark Souls Remastered*, *Sekiro*, *Skyrim SE*, *Prey*, *Hades II*) hit **50-120 fps** at 720p Low, while heavier 3D runs around 30-45 fps. Retroid Pocket 5: 2D and light 3D run well, heavy 3D runs at 10-30 fps and the device gets hot. The games pages above have numbers per title.
- DirectX 12 Feature Level 12_1 games (*Hades II*, *ELDEN RING*, *The Witcher 3*) work on Odin 3 and RP6 (and *Hades II* runs on RP5), while DirectX 12 Shader Model 6.6 / Unreal Engine 5-only games do not start on RP5/RP6 and need `-dx11` on the Odin 3.
- Native Linux games cannot run: Valve's ARM64 Steam client has no Linux x86 runtime, so every game goes through Proton (this works fine; it just means the Windows build is what you get).
- Holodor runs Valve's ARM64 Steam client, which Valve builds for its own hardware (the Steam Frame) and does not support anywhere else. Bugs in the client itself, as opposed to in Holodor, may stay unfixed; Valve closes ARM reports on its tracker as unsupported.
- Kernel-level anti-cheat (EAC, BattlEye) doesn't work. This is an ARM-wide problem that Valve is still figuring out.
- The Steam overlay glitches out in some heavier games. There's a workaround included; working on a real fix.
- Decky Loader may offer you its own update. Decline it. Decky updates arrive through Holodor Control's Updater with everything else.
- Steam needs free space to install games; keep a few GB spare on the drive or installs can stall the device.

## Installation

Read the guide for your device: **[AYN Odin 3](INSTALL-odin3.md)**, **[Retroid Pocket 6](INSTALL-rp6.md)**, or **[Retroid Pocket 5](INSTALL-rp5.md)**.

**TL;DR:** Write the image to an SD card. From Android, run the two scripts on the card: one backs up your stock bootloader (keep that backup!), the other installs the Holodor boot menu. Boot from the SD card to try Holodor. If you like it, run the Holodor Installer app in desktop mode, and this will deploy Holodor to internal storage alongside Android. The guide also covers going back to stock.

## Building from Source

The repo is the build system (forked from `pocknix-os`). Run `make kernel`, `make packages`, `make build`, and `make sd-image`. The scripts in `scripts/` are documented at the top and will yell at you if you're missing dependencies.

**Why the weird requirement below:** Holodor is an ARM64 OS, but you're probably building it on an x86 PC. It uses `qemu-user` registered via `binfmt_misc` to run ARM binaries during the build (same way Docker runs arm64 containers). You need the `C` flag enabled because the build switches users (running `pacman` as root and `makepkg` as a standard user).

**Prerequisites:**
* A Linux machine. Arch users: `pacman -S qemu-user-static qemu-user-static-binfmt` (this sets the `C` flag automatically). Ubuntu/Debian users: `apt install qemu-user-static binfmt-support`, then verify `/proc/sys/fs/binfmt_misc/qemu-aarch64` shows a `C` flag.
* Root access (the scripts mount loop devices and chroot).
* ~50 GB of free space and a lot of patience. The initial package build takes hours.

*(A Dockerfile to make this a one-click build is on the roadmap; not started.)*

## Credits

This project stands on the shoulders of giants. Thanks to:

- **[ROCKNIX](https://github.com/ROCKNIX)**: The SM8750, SM8550, and SM8250 kernel bring-up, device trees, bootloader foundations, and the gamescope rotation patches.
- **[OpenHandheldCollective/OpenABL](https://github.com/OpenHandheldCollective/OpenABL)**: The graphical Qualcomm ABL bootloader (GPL-3.0-or-later). Holodor's modified `OpenABL v1.1` fork (adding SM8250/SM8550 hardware TE-synced double-buffered rendering, 100 Hz QUPv3 GENI UART gamepad navigation, Retroid Pocket 6 & Retroid Pocket Nova support, Volume-Down Fastboot escape hatch, and `devinfo` settings sync) is published at **[transentient/OpenABL](https://github.com/transentient/OpenABL)** as well as in [`scripts/holodor-openabl-v1.1.patch`](scripts/holodor-openabl-v1.1.patch) and [`scripts/build-openabl.sh`](scripts/build-openabl.sh). The 1-tap `BootHolodor.apk` reboot-to-Linux launcher is built from source by [`scripts/build-boot-holodor-apk.py`](scripts/build-boot-holodor-apk.py).
- **[Valve](https://store.steampowered.com) & [Collabora](https://www.collabora.com)**: For Holo Core itself.
- **[ArmadaOS](https://github.com/armada-os)**: The original Odin SteamOS pioneers. We use their haptics work, suspend fixes, and fan curve editor.
- **[batocera.pocket](https://github.com/darkplace/batocera.pocket)** (lukemotion/suckbluefrog): The stick-LED driver and Wi-Fi fixes.
- **[shuuri-labs/pocknix-os](https://github.com/shuuri-labs/pocknix-os)**: The build harness this repo is forked from (forked at **[transentient/pocknix-os](https://github.com/transentient/pocknix-os)**).
- **Teguh Sobirin**: Odin 3 and Retroid Pocket audio UCM.
- The devs behind **FEX-Emu**, **Mesa/Turnip**, and **InputPlumber**.
- **[CachyOS](https://github.com/CachyOS)**: The ARM64 Proton build Holodor ships.
- The AYN Odin 3 Linux Discord community for testing and bug reports.
- AYN and Retroid for building solid handhelds with great ARM chips, even if we are squishing their firmware into a tiny partition.

## License

GPL-2.0 (see [LICENSE](LICENSE)); OpenABL bootloader components (`abl_signed-SM8250.elf`, `abl_signed-SM8550.elf`, `abl_signed-SM8750.elf`) are GPL-3.0-or-later (see [LICENSE.GPL3](LICENSE.GPL3), [`scripts/holodor-openabl-v1.1.patch`](scripts/holodor-openabl-v1.1.patch), and [transentient/OpenABL](https://github.com/transentient/OpenABL); both `LICENSE.GPL3` and `holodor-openabl-v1.1.patch` are also bundled alongside the binaries in `/flash/holodor_abl/` on every SD image). Boot art, `OpenABL` wordmark, and app icon by **ssalmon** (CC-BY 4.0).

*Disclaimer: Not affiliated with Valve, AYN, or Retroid. Steam is Valve's trademark. Installing to internal storage will factory-reset your Android partition. Flash at your own risk.*
