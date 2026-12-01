export interface GameTweak {
  enabled?: boolean;
  name?: string;
  fexProfile?: string;
  /** Per-game Turnip Vulkan driver variant ("", "winnative", "user:<name>"); "" = System default. */
  turnipDriver?: string;
  /** Per-game power profile ("", "eco", "balanced", "performance", "max"); "" = System default. */
  powerProfile?: string;
  /** Audio buffer in ms (PULSE_LATENCY_MSEC exported by pocknix-proton-wrapper); "" = game default. */
  audioLatency?: string;
  /** Run the panel at its highest refresh rate (120 Hz) for this game; default is the lowest (60 Hz). */
  refresh120?: boolean;
  /** Let Proton's game-specific fixes (protonfixes) run; off by default because their winetricks steps hang here. */
  protonfixes?: boolean;
  [key: string]: any;
}

export interface Tweaks {
  global: Record<string, any>;
  games: Record<string, GameTweak>;
}

export interface InstalledGame {
  appid: string;
  name: string;
}

export interface FexProfile {
  label: string;
  config?: Record<string, string>;
}

export interface TurnipDriver {
  id: string;
  label: string;
  version?: string;
}

export interface GameRef {
  appid: string;
  name: string;
  nonSteam?: boolean;
}

export interface FanCurve {
  label: string;
  /** "tempC:pwm,tempC:pwm,..." sorted by temperature, pwm 0-255 */
  curve: string;
  factory: boolean;
}

export interface FanStatus {
  temp: number | null;
  pwm: number | null;
  percent: number | null;
}

export interface Config {
  fanMode: string;
  fanCurves: Record<string, FanCurve>;
  powerMode: string;
  chargeLimit: number;
  bypassCharging?: boolean;
  canBypassCharging?: boolean;
  ledColor: string;
  ledMode: string;
  stickCenters: string;
  canBootAndroid?: boolean;
  lavdMode: string;
  downloadInhibitMode: string;
  oledIdleMode?: string;
  tweaks: Tweaks;
  fexProfiles: Record<string, FexProfile>;
  turnipDrivers?: TurnipDriver[];
  installedGames: InstalledGame[];
  game?: GameRef | null;
  selectedGame?: GameRef | null;
}

export interface DropdownChoice {
  data: string;
  label: string;
}

export interface UpdateInfo {
  name: string;
  current: string;
  latest: string;
}

export interface UpdateStatus {
  running: boolean;
  log: string;
  exitCode: number | null;
}

export interface SdcardInfo {
  present: boolean;
  device?: string;
  sizeBytes?: number;
  fstype?: string;
  label?: string;
  mountpoint?: string;
}
