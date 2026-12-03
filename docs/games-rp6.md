# Games tested on the Retroid Pocket 6

 Holodor on the **Retroid Pocket 6** runs on Qualcomm's **Snapdragon 8 Gen 2 (`QCS8550` / `sm8550`)** — 1× Cortex-X3 @ 3.19 GHz + 4× Cortex-A715/A710 @ 2.80 GHz + 3× Cortex-A510 @ 2.02 GHz, **Adreno 740 GPU**, 8 GB / 12 GB LPDDR5x RAM, and a **5.5" 1920×1080 120 Hz AMOLED (`vtdr6130`)** display.

By default, Holodor caps frame pacing at **60 fps** for battery life and consistent frame times, and automatically seeds **`1280x720` with a Low quality preset** on first launch for demanding 3D engines (preserving any changes you make afterward). Toggle **"120 Hz Screen"** in **Quick Access > Decky > Holodor Control** (`POCKNIX_PANEL_MAX_REFRESH=120`) whenever you want up to 120 fps in lighter titles.

> **Benchmark baseline note:** The 32-game SM8550 / Adreno 740 benchmark table below was captured on Holodor's `sm8550` stack (`proton-cachyos` `11.0-20261015-slr` ARM64 + `FEX-2610`, `balanced` 550 MHz GPU cap vs `performance` 680 MHz GPU ceiling) on the 4:3 `1280x960` SM8550 panel ([games-rpnova.md](games-rpnova.md)). Because the RP6's 16:9 `1280x720` first-launch preset renders **25% fewer pixels per frame** (`921,600` vs `1,228,800` at `1280x960`), GPU-bound 3D games on the Retroid Pocket 6 match or slightly exceed these frame rates at `720p Low` (and *Slay the Spire* 1 & 2 now launch and run at a locked 60/120 fps following the `fex-emu 2610-2` HotSpot JIT fix). Comparison numbers for the Retroid Pocket 5 (`sm8250` / Adreno 650) and AYN Odin 3 (`sm8750` / Adreno 830) are in [games-rp5.md](games-rp5.md) and [games-odin3.md](games-odin3.md).

## Summary Table (SM8550 / Adreno 740)

| Game | Engine / API | Scene | 60 fps (`balanced`) | 120 Hz / `performance` | Notes |
|---|---|---|---|---|---|
| Vampire Survivors | Unity 2D, DX11 | Inlaid Library, active combat | **59.4 fps**, flat | **103.5 fps** at 120 Hz | Runs at 220 MHz GPU floor (`49–51 °C` at 60 fps). |
| Celeste | FNA / XNA 2D, Vulkan | Prologue gameplay | **59.9 fps**, flat | **59.9 fps** (engine cap) | Game's own 60 fps cap; runs at 220 MHz GPU floor. |
| Stardew Valley | MonoGame 2D, OpenGL | Farmhouse / menu | **60.0 fps**, flat | **60.0 fps** (engine cap) | Locked 60.0 fps at 220 MHz GPU floor (`0.00%` outliers). |
| Terraria | XNA / .NET 2D, DX9 | Animated parallax menu | **59.9 fps**, flat | **59.7 fps**, flat | ~3 min Mono/.NET JIT pass on very first launch, then locked 60 fps at 220 MHz GPU floor. |
| Undertale | GameMaker 2D, DX9 (32-bit) | Intro sequence | **30.0 fps**, flat | **30.0 fps** (engine cap) | Game's own 30 fps cap at 220 MHz GPU floor. |
| Cuphead | Unity 2D, DX11 | Inkwell Isle I overworld | **59.9 fps**, flat | **119.3 fps**, flat at 120 Hz | Locked 120 fps at 220 MHz GPU floor. |
| Balatro | LÖVE 2D, OpenGL | Blind gameplay | **59.9 fps**, flat | **119.7 fps**, flat at 120 Hz | Locked 60 or 120 fps at `220–295 MHz` GPU. |
| Dead Cells | Heaps 2D, DX11 | Prisoner's Quarters gameplay | **60.0 fps**, flat | **60.0 fps**, flat | Locked 60.0 fps at 220 MHz GPU floor. |
| Hollow Knight | Unity 2D, DX11 | King's Pass gameplay | **60.0 fps**, flat | **119.8 fps**, flat at 120 Hz | Locked 120 fps in `balanced` mode (`550 MHz` GPU). |
| Hades | Supergiant 2D, DX11 | Tartarus, first chamber | **60.0 fps**, flat | **60.0 fps**, flat | Locked 60.0 fps at 220 MHz GPU floor (`0.00%` outliers). |
| Hades II | The Forge, Vulkan / DX12 | The Crossroads training grounds | **59.8 fps**, flat | **119.5 fps**, flat at 120 Hz | Locked **120 fps** in `balanced` mode; Xbox 360 virtual controller profile auto-configured. |
| Slay the Spire | libGDX / Java 8, OpenGL | Act 1 combat | **60.0 fps**, flat | **120.0 fps** at 120 Hz | Fixed in `fex-emu 2610-2` (`0007` HotSpot/JVM load preservation) + `holodor-steam 0.1.0-74`. |
| Octopath Traveler II | Unreal Engine 4, DX11 | 3D HD-2D world dioramas | **60.0 fps**, flat | **59.9 fps**, flat | Seeded to `720p Low` (`bUseD3D12InGame=False`); locked 60.0 fps at `475 MHz` GPU. |
| Portal | Source, DX9 | Testchamber 00 | **59.8 fps**, flat | **60.0 fps**, flat | Locked 60.0 fps (RP5: ~40 fps uneven). |
| Portal 2 | Source, DX9 | Opening hotel room | **60.0 fps**, flat | **60.0 fps**, flat | Locked 60.0 fps (`475–550 MHz` GPU). |
| Half-Life 2 | Source, DX9 | Point Insertion (City 17) | **60.0 fps**, flat | **59.9 fps**, flat | Locked 60.0 fps. |
| Fallout: New Vegas | Gamebryo, DX9 | Doc Mitchell's house | **60.0 fps**, flat | **60.0 fps**, flat | Launcher bypassed and `FalloutPrefs.ini` seeded automatically; locked 60.0 fps at 220 MHz GPU floor. |
| The Talos Principle | Serious Engine 4, DX11 | Roman ruins 3D scene | **60.0 fps**, flat | **60.0 fps**, flat | Locked 60.0 fps at `295 MHz` GPU. |
| Prey | CryEngine V, DX11 | Morgan Yu's apartment | **60.0 fps**, flat | **59.9 fps**, flat | Big-core `WINE_CPU_TOPOLOGY` + Low preset seeded automatically; locked 60.0 fps (**~1.5x faster than RP5**). |
| Skyrim Special Edition | Creation Engine, DX11 | Helgen outdoor dragon attack | **59.9 fps**, flat | **60.0 fps**, flat | Launcher bypassed + Low preset seeded automatically; locked 60 fps in `balanced`. |
| SIGNALIS | Unity 3D, DX11 | Penrose-512 wreck interior | **60.0 fps**, flat | **71+ fps** at 120 Hz | Locked 60 fps in `balanced` (`390–465 MHz` GPU). |
| Dark Souls Remastered | FromSoftware, DX11 | Undead Asylum | **59.9 fps**, flat | **59.3 fps**, flat | Full 60 fps game speed in `balanced` (**1.9x faster than RP5**, no fixed-tick slow-motion). |
| Vanquish | PlatinumGames, DX9 | Act 1-1 Colony interior | **57.3 fps** (`balanced`) | **60.0 fps**, flat (`performance`) | Seeded to `1280x720` Normal (**2.3x–2.4x faster than RP5**). |
| Sekiro: Shadows Die Twice | FromSoftware, DX11 | Ashina Reservoir | **46.6+ fps** (`balanced`) | **56–60 fps** (`performance`) | **~3.1x faster than RP5** (`17–18 fps` at 720p Low), matching Odin 3 (`56–58 fps`). |
| Deep Rock Galactic | Unreal Engine 4, DX11 | Tutorial cave | **45+ fps** (`balanced`) | **51+ fps** (`performance`) | Seeded to `720p Low` (`bUseD3D12InGame=False`); **1.6x–1.8x faster than RP5**. |
| Alan Wake | Remedy, DX9 | Nightmare Lighthouse | **42+ fps** (`balanced`) | **50+ fps** (`performance`) | Seeded to `720p Low`; smooth frame pacing (`0.00%` outliers). |
| Outer Wilds | Unity 3D, DX11 | Timber Hearth village | **40+ fps** (`balanced`) | **52+ fps** (`performance`) | Low preset seeded automatically (**~2.2x faster than 1080p Medium**). |
| Risk of Rain 2 | Unity 3D, DX11 | Distant Roost (Stage 1) | **39+ fps** (`balanced`) | **41+ fps** (`performance`) | Seeded to `720p Low` (**~1.5x faster than RP5**). |
| Subnautica | Unity 3D, DX11 | Lifepod 5 interior | **32+ fps** (`balanced`) | **40+ fps** (`performance`) | Seeded to `720p Low` with controller enabled out of the box. |
| Observer | Unreal Engine 4, DX11 | Apartment intro | **30.4+ fps**, flat | **37.5+ fps**, flat (`performance`) | Mouse-only `GameGuide` launcher bypassed automatically. |
| Disco Elysium: The Final Cut | Unity 3D, DX11 | Martinaise docks | **22.6 fps**, flat | **27.6 fps**, flat (`performance`) | Seeded to `1280x720` Low, matching Odin 3 (`27 fps`). |
| Jusant | Unreal Engine 5.1, DX12 only | — | does not start | — | Requires DirectX 12 SM6.6 shaders (`DXGI_ERROR_DEVICE_REMOVED` on current Turnip `a740`). |
