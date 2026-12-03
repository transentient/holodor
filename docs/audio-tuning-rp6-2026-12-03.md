# RP6 Speaker Acoustic Measurement & DSP Calibration (2026-12-03)

## 1. Measurement Rig & Hardware Ground Truth
- **Microphone**: RØDE VideoMic NTG (`hw:1,0`, `S24_3LE` @ 48 kHz, ALSA `'Mic Capture Volume' = 0` / `0.00 dB`, room floor `-52.5 dBFS` RMS).
- **Device Under Test**: Retroid Pocket 6 (`root@192.168.1.75`, internal UFS install, `linux-holodor-sm8550 7.1.2-24`).
- **Hardware Signal Chain**:
  - AudioReach `MultiMedia1` (`stream0.vol_ctrl0 = 8192`, unity `0.0 dB` Q13) -> `PRIMARY_MI2S_RX` (48 kHz 16-bit I2S)
  - Dual I2C Smart PAs (`awinic,aw88166`): `spk_amp_l@34` (`0-0034`, `I2SCTRL1 = 0x0408` Left slot, `SYSCTRL = 0x5640` DSP active, `SYSCTRL2 = 0x8000` `0 dB`) and `spk_amp_r@35` (`0-0035`, `I2SCTRL1 = 0x0808` Right slot, `SYSCTRL = 0x5640`, `SYSCTRL2 = 0x8000` `0 dB`).
- **Android `super` (`vendor_a`) Firmware Audit**:
  - Extracted `/vendor/firmware/aw883xx_acf.bin` (`144,920 B`, SHA-256 `91b574ddb12139206456088fb211ecb39af4e0e05cbeb97217aa36b44262b1c5`) and `/dev/disk/by-partlabel/dtbo_a`.
  - Decoded `ACF_SEC_TYPE_MULTIPLE_BIN` (`DATA_TYPE_REGISTER`, `DATA_TYPE_DSP_CFG`, `DATA_TYPE_DSP_FW`): Retroid shipped the generic `proj=A1901 cust=X7` (RP Nova) smart-PA container (`DSP_CFG crc32=0xb472de65`, `DSP_FW crc32=0xf1788a0f`, `SYSCTRL2=0x800b` `-5.5 dB`, inverted L/R `ch=0/1` slot order vs Odin 2) with **no RP6 enclosure EQ**.
  - Keeping `odin2/aw883xx_acf.bin` (`SYSCTRL2=0x8000` `0 dB`, matching `qcs8550-retroidpocket-rp6.dts` `ch=1/0`) preserves `+5.5 dB` more hardware PA headroom and exact L/R channel mapping while PipeWire `pocknix-speaker-dsp` performs the exact RP6 acoustic inverse EQ + lookahead limiting.

## 2. RØDE VideoMic NTG 22-Band 1/3-Octave Baseline vs Calibrated DSP (`vol=1.0`)
- **Baseline summary (`00_stock_odin2_acf_no_dsp.wav`)**:
  - Pink Noise (`-12 dBFS` in): `-21.4 dBFS` RMS, `-8.1 dBFS` peak (crest `13.3 dB`)
  - Ceiling `1 kHz` (`-1 dBFS` in): `f0 = -12.8 dBFS`, `H2 = -24.5 dBc`, `H3 = -24.3 dBc`
  - Ceiling `400 Hz` (`-1 dBFS` in): `f0 = -28.1 dBFS`, `H2 = -17.4 dBc`, `H3 = -18.3 dBc`
  - Bass-Burst Pumping (`1 kHz` `-26 dBFS` probe + `220 Hz` `-2 dBFS` bursts): **`-2.24 dB`** (cone excursion limiting in AW88166)
  - Spectral Balance vs Mid (`630–2500 Hz` = `-14.1 dBFS`): Warmth (`200–400 Hz`) = **`-36.6 dBFS` (`-22.5 dB`)**, `4000 Hz` spike = **`-7.1 dBFS` (`+5.7 dB` over `1 kHz`)**, Treble (`8–12.5 kHz`) = **`-38.9 dBFS` (`-24.8 dB`)**.

| Band (Hz) | Stock Measured (dBFS) | Stock vs 1 kHz | DSP Net Gain (`+10 dB` PG) | Calibrated Acoustic (dBFS) | Calibrated vs 1 kHz |
|---:|---:|---:|---:|---:|---:|
| 125 | -52.3 | -39.5 dB | -5.8 dB | -58.1 | -43.1 dB |
| 160 | -47.1 | -34.3 dB | +0.9 dB | -46.2 | -31.2 dB |
| 200 | -43.0 | -30.2 dB | +5.5 dB | -37.5 | -22.5 dB |
| 250 | -40.8 | -28.0 dB | +8.5 dB | -32.3 | -17.3 dB |
| 315 | -34.1 | -21.3 dB | +9.9 dB | -24.2 | -9.2 dB |
| 400 | -28.6 | -15.8 dB | +9.7 dB | -18.9 | -3.9 dB |
| 500 | -23.4 | -10.6 dB | +8.1 dB | -15.3 | **-0.3 dB** |
| 630 | -18.9 | -6.1 dB | +4.6 dB | -14.3 | **+0.7 dB** |
| 800 | -11.4 | +1.4 dB | -1.0 dB | -12.4 | **+2.6 dB** |
| 1000 | -12.8 | 0.0 dB | -2.2 dB | -15.0 | **0.0 dB** |
| 1250 | -10.8 | +2.0 dB | -3.4 dB | -14.2 | **+0.8 dB** |
| 1600 | -14.2 | -1.3 dB | -0.8 dB | -15.0 | **0.0 dB** |
| 2000 | -14.6 | -1.8 dB | -0.5 dB | -15.1 | **-0.1 dB** |
| 2500 | -16.2 | -3.4 dB | -0.8 dB | -17.0 | **-2.0 dB** |
| 3150 | -11.8 | +1.0 dB | -5.2 dB | -17.0 | **-2.0 dB** |
| 4000 | **-7.1** | **+5.7 dB** | **-9.2 dB** | -16.3 | **-1.3 dB** |
| 5000 | -19.6 | -6.8 dB | +2.7 dB | -16.9 | **-1.9 dB** |
| 6300 | -22.3 | -9.5 dB | +7.6 dB | -14.7 | **+0.3 dB** |
| 8000 | -27.7 | -14.9 dB | +9.7 dB | -18.0 | **-3.0 dB** |
| 10000 | -42.3 | -29.5 dB | +10.8 dB | -31.5 | -16.5 dB |
| 12500 | -46.7 | -33.9 dB | +11.4 dB | -35.3 | -20.3 dB |
| 16000 | -62.9 | -50.1 dB | +11.8 dB | -51.1 | -36.1 dB |

## 3. Production Filter Chain (`speaker-dsp-rp6.conf`)
- **Excursion protection**: 4th-order Linkwitz-Riley (`HIGHPASS=190`, `HIGHPASS_ORDER=4`, dual `bq_highpass` `Q=0.707`) removes sub-160 Hz cone excursion so `fastLookaheadLimiter` (`POST_GAIN=10.0`, `LIMIT=-0.1`, `RELEASE=0.4`) and the AW88166 smart PA never pump on bass transients.
- **Broadband loudness & volume scale**: Pink-noise broadband body increases by **`+4.9 dB`** while eliminating the `+5.7 dB` `4 kHz` spike, aligning the PipeWire software volume curve (`0.216` / `60%` default route volume, `pocknix_speaker_dsp` pinned to unity `1.0`) with RP5 and Odin 3.
