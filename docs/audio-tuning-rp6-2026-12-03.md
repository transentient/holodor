# RP6 Speaker Acoustic Measurement & Closed-Loop DSP Calibration (2026-12-03)

## 1. Measurement Rig & Hardware Ground Truth
- **Microphone**: RØDE VideoMic NTG (`hw:1,0`, `S24_3LE` @ 48 kHz, ALSA `'Mic Capture Volume' = 0` / `0.00 dB`, room floor `-52.5 dBFS` RMS).
- **Device Under Test**: Retroid Pocket 6 (`root@192.168.1.75`, internal UFS install, `linux-holodor-sm8550 7.1.2-24`).
- **Three Key Hardware Discoveries on the Live Rig**:
  1. **Why the volume scale felt broken (`60%–100%` flat-topped)**: Inside `odin2/aw883xx_acf.bin`, Awinic's on-chip `AW88166` smart-PA DSP applies ~`+12 dB` internal makeup gain into an internal `-12 dBFS` AGC ceiling. With `LIMIT = -0.1 dBFS`, `60%, 70%, 85%, and 100%` slider all measured within `0.7 dB` (`-25.3 .. -24.7 dBFS` @ 1 kHz). Matching `LIMIT = -11.0` / `POST_GAIN = -2.5` to the `AW88166` linear ceiling cured the dead `60%–100%` zone completely while keeping the **exact same `-12.2 dBFS` maximum acoustic ceiling** at `100%`.
  2. **Dipole phase cancellation from aggressive stereo widening**: `WIDTH = 1.8` (`Gain 2 = -0.4`) caused `-14.2 dB` out-of-phase acoustic cancellation on the right channel (`-23.8 -> -38.0 dBFS`). Setting `WIDTH = 1.12` restored full stereo output (`-24.3 dBFS`) with subtle air.
  3. **Sub-230 Hz `AW88166` excursion ducking**: Boosting `<230 Hz` drove the `AW88166` `Xmax` protection into `-5.43 dB` broadband ducking. Moving the 24 dB/oct Linkwitz-Riley high-pass to `230 Hz` (`HIGHPASS=230`, `HIGHPASS_ORDER=4`) reduced bass-burst pumping to **`+0.49 dB`** while allowing `+5.5 dB` boost at `520 Hz` (`400–650 Hz` efficient chest band).

## 2. Live RØDE VideoMic NTG Measured Results: Stock vs Final Master (`05b`)

### 2.1 Everyday Listening Level (`65–70%` Slider) — 22-Band 1/3-Octave Response

| Band (Hz) | Stock Measured (`vol=0.65`) | Stock vs 1 kHz | Final Master Measured (`vol=0.70`) | Final Master vs 1 kHz | Measured Tone Improvement |
|---:|---:|---:|---:|---:|---:|
| 315 | -45.1 dBFS | -24.6 dB | -42.0 dBFS | -18.5 dB | **+6.1 dB warmer** |
| 400 | -38.7 dBFS | -18.2 dB | -31.0 dBFS | **-7.5 dB** | **+10.7 dB warmer** |
| 500 | -33.3 dBFS | -12.9 dB | -25.7 dBFS | **-2.1 dB** | **+10.8 dB warmer** |
| 630 | -31.5 dBFS | -11.1 dB | -26.0 dBFS | **-2.5 dB** | **+8.6 dB fuller chest** |
| 800 | -22.6 dBFS | -2.1 dB | -23.7 dBFS | **-0.2 dB** | Flat (`0.0 dB` target) |
| 1000 | -20.5 dBFS | 0.0 dB | -23.5 dBFS | **0.0 dB** | Reference (`0.0 dB`) |
| 1250 | -17.4 dBFS | +3.1 dB | -23.2 dBFS | **+0.4 dB** | `-2.7 dB` nasal peak removed |
| 1600 | -21.5 dBFS | -1.0 dB | -24.2 dBFS | **-0.6 dB** | Flat |
| 2000 | -21.7 dBFS | -1.3 dB | -23.4 dBFS | **+0.2 dB** | Flat |
| 2500 | -23.0 dBFS | -2.6 dB | -25.0 dBFS | **-1.5 dB** | Smooth presence |
| 3150 | -20.8 dBFS | -0.3 dB | -25.4 dBFS | **-1.9 dB** | Glare removed |
| 4000 | -16.0 dBFS | **+4.4 dB** | -23.7 dBFS | **-0.2 dB** | **`+4.4..+5.7 dB` tinny spike eliminated** |
| 6300 | -32.2 dBFS | -11.7 dB | -28.6 dBFS | **-5.1 dB** | **+6.6 dB crisper air** |
| 8000 | -37.5 dBFS | -17.0 dB | -33.9 dBFS | **-10.4 dB** | **+6.6 dB crisper treble** |

### 2.2 Full-Volume (`100%`) Ceiling, THD & Pumping (Live RØDE NTG)
- **Stock (`vol=1.0`)**: `1 kHz` ceiling `-12.8 dBFS` (`H2 -24.5 dBc`, `H3 -24.3 dBc`), `4 kHz` spike `-7.1 dBFS` (`+5.7 dB`), bass-burst pumping **`-2.24 dB`**.
- **Final Master (`vol=1.0`)**: `1 kHz` ceiling **`-12.2 dBFS`** (`H2 -25.8 dBc`, `H3 -26.3 dBc`), `800–4000 Hz` within `-0.1 .. -3.8 dB` (`4 kHz = -14.2 dBFS`), bass-burst pumping **`+0.49 dB`**.

### 2.3 Measured Volume Slider Law (`100% -> 20%`, Live RØDE NTG)

| Slider % | Before (`LIMIT=-0.1`, 1 kHz vs 100%) | Final Master (`LIMIT=-11.0`, 1 kHz vs 100%) | Final Master Broadband RMS |
|---:|---:|---:|---:|
| 100% | 0.0 dB | **0.0 dB** | -22.3 dBFS |
| 85% | -0.5 dB *(flat)* | **-0.8 dB** (`-1.2 dB` RMS) | -23.5 dBFS |
| 70% | -0.7 dB *(flat)* | **-5.5 dB** | -28.1 dBFS |
| 60% | -0.7 dB *(flat)* | **-11.2 dB** | -33.8 dBFS |
| 50% | -3.6 dB | **-16.4 dB** | -39.0 dBFS |
| 40% | -11.4 dB | **-22.7 dB** | -44.5 dBFS |
| 30% | -19.5 dB | **-32.0 dB** | -49.9 dBFS |
| 20% | -32.6 dB | **-44.5 dB** | -51.5 dBFS |
