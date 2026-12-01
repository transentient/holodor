from pathlib import Path

from .system import atomically_write, run_cmd

# Both mode files live in /var/lib/pocknix and hold one bare word; both daemons treat an
# unknown/absent value as the default, so a bad write degrades gracefully.
FAN_MODE_FILE = Path("/var/lib/pocknix/fan-mode")
LAVD_MODE_FILE = Path("/var/lib/pocknix/lavd-mode")
POWER_MODE_FILE = Path("/var/lib/pocknix/power-mode")
DOWNLOAD_INHIBIT_FILE = Path("/var/lib/pocknix/download-inhibit-mode")
OLED_IDLE_FILE = Path("/var/lib/pocknix/oled-idle-mode")

FAN_DEFAULT = "quiet"   # curve names: built-in + user curves, see fan_curves.py
LAVD_MODES = ("autopilot", "performance")
LAVD_DEFAULT = "performance"
POWER_MODES = ("eco", "balanced", "performance")
POWER_DEFAULT = "balanced"
DOWNLOAD_INHIBIT_MODES = ("always", "plugged", "never")
DOWNLOAD_INHIBIT_DEFAULT = "always"
OLED_IDLE_MODES = ("default", "aggressive", "relaxed", "off")
OLED_IDLE_DEFAULT = "default"


def _read_mode(path, allowed, default):
    try:
        mode = path.read_text(encoding="utf-8").strip()
    except OSError:
        return default
    return mode if mode in allowed else default


def fan_mode():
    from .fan_curves import valid_names
    return _read_mode(FAN_MODE_FILE, valid_names(), FAN_DEFAULT)


def lavd_mode():
    # pocknix-lavd-mode also accepts balanced/powersave for experiments; the UI only
    # offers autopilot/performance, so map anything else back to the default.
    return _read_mode(LAVD_MODE_FILE, LAVD_MODES, LAVD_DEFAULT)


def power_mode():
    return _read_mode(POWER_MODE_FILE, POWER_MODES, POWER_DEFAULT)


def set_power_mode(mode):
    if mode not in POWER_MODES:
        raise ValueError(f"unknown power mode: {mode!r}")
    # The helper applies cpu/gpu caps immediately and persists the mode itself.
    run_cmd(["/usr/local/bin/pocknix-power-mode", mode])


def download_inhibit_mode():
    return _read_mode(DOWNLOAD_INHIBIT_FILE, DOWNLOAD_INHIBIT_MODES, DOWNLOAD_INHIBIT_DEFAULT)


def set_download_inhibit_mode(mode):
    if mode not in DOWNLOAD_INHIBIT_MODES:
        raise ValueError(f"unknown download inhibit mode: {mode!r}")
    # pocknix-download-inhibit re-reads this file every loop (<= 45 s); no restart needed.
    atomically_write(DOWNLOAD_INHIBIT_FILE, mode + "\n", 0o644)


def oled_idle_mode():
    return _read_mode(OLED_IDLE_FILE, OLED_IDLE_MODES, OLED_IDLE_DEFAULT)


def set_oled_idle_mode(mode):
    if mode not in OLED_IDLE_MODES:
        raise ValueError(f"unknown oled idle mode: {mode!r}")
    # pocknix-powerd re-reads this file every rescan tick (5 s); no restart needed.
    atomically_write(OLED_IDLE_FILE, mode + "\n", 0o644)


def set_fan_mode(mode):
    from .fan_curves import valid_names
    if mode not in valid_names():
        raise ValueError(f"unknown fan curve: {mode!r}")
    # pocknix-fancontrol re-reads this file every curve tick (~3s); no restart needed.
    atomically_write(FAN_MODE_FILE, mode + "\n", 0o644)


def set_lavd_mode(mode):
    if mode not in LAVD_MODES:
        raise ValueError(f"unknown lavd mode: {mode!r}")
    # The helper persists the mode and restarts pocknix-lavd.service (live scheduler swap).
    proc = run_cmd(["/usr/local/bin/pocknix-lavd-mode", mode], timeout=30)
    if proc is None:
        raise RuntimeError("pocknix-lavd-mode failed to spawn")
    if proc.returncode != 0:
        raise RuntimeError(f"pocknix-lavd-mode failed (rc={proc.returncode}): {(proc.stderr or '').strip()[:300]}")


# --- battery charge limit & bypass charging (care thresholds the kernel honors:
#     stop charging at END, resume at START; "100" = charge to full / limit off;
#     bypass charging = constant_charge_current 0 so AC powers the system while
#     the battery neither charges nor discharges) ---
CHARGE_LIMIT_FILE = Path("/var/lib/pocknix/charge-limit")
BYPASS_CHARGING_FILE = Path("/var/lib/pocknix/bypass-charging")
CHARGE_LIMITS = (80, 85, 90, 100)
CHARGE_DEFAULT = 100


def _power_supplies():
    return sorted(Path("/sys/class/power_supply").glob("*"))


def charge_limit():
    try:
        v = int(CHARGE_LIMIT_FILE.read_text(encoding="utf-8").strip())
        if v in CHARGE_LIMITS:
            return v
    except (OSError, ValueError):
        pass
    for p in _power_supplies():
        try:
            v = int((p / "charge_control_end_threshold").read_text().strip())
            if v in CHARGE_LIMITS:
                return v
        except (OSError, ValueError):
            continue
    return CHARGE_DEFAULT


def set_charge_limit(pct):
    pct = int(pct)
    if pct not in CHARGE_LIMITS:
        raise ValueError(f"charge limit {pct} not in {CHARGE_LIMITS}")
    atomically_write(CHARGE_LIMIT_FILE, f"{pct}\n", 0o644)
    run_cmd(["/usr/local/bin/pocknix-charge-full"], timeout=5)


def can_bypass_charging():
    for p in _power_supplies():
        if (p / "constant_charge_current").exists():
            return True
    return False


def bypass_charging():
    try:
        return BYPASS_CHARGING_FILE.read_text(encoding="utf-8").strip() in ("1", "on", "true")
    except OSError:
        return False


def set_bypass_charging(enabled):
    val = "1" if enabled else "0"
    atomically_write(BYPASS_CHARGING_FILE, f"{val}\n", 0o644)
    run_cmd(["/usr/local/bin/pocknix-charge-full"], timeout=5)


# --- thumbstick RGB (HTR3212 rings via pocknix-stick-leds) ---
LED_COLOR_FILE = Path("/var/lib/pocknix/led-color")
LED_MODE_FILE = Path("/var/lib/pocknix/led-mode")
LED_DEFAULT = "ff6600"
LED_MODES = ("off", "static", "rainbow", "breathe")
LED_MODE_DEFAULT = "off"


def led_color():
    try:
        c = LED_COLOR_FILE.read_text().strip()
    except OSError:
        return LED_DEFAULT
    return c if c else LED_DEFAULT


def set_led_color(hexcolor):
    hexcolor = str(hexcolor).lstrip("#").lower()
    if len(hexcolor) != 6 or any(c not in "0123456789abcdef" for c in hexcolor):
        raise ValueError(f"bad led color: {hexcolor!r}")
    run_cmd(["/usr/local/bin/pocknix-stick-leds", "save", hexcolor])


def led_mode():
    try:
        m = LED_MODE_FILE.read_text().strip()
    except OSError:
        return LED_MODE_DEFAULT
    return m if m in LED_MODES else LED_MODE_DEFAULT


def set_led_mode(mode):
    if mode not in LED_MODES:
        raise ValueError(f"bad led mode: {mode!r}")
    run_cmd(["/usr/local/bin/pocknix-stick-leds", "mode", mode])


# --- per-unit stick centres (rsinput module params via pocknix-input-calibration) ---
import json as _json

def stick_centers():
    """Saved centres from /etc/pocknix/input-calibration.conf as 'lx/ly/rx/ry' text, '' if none."""
    try:
        conf = {}
        for line in open("/etc/pocknix/input-calibration.conf"):
            if "=" in line and not line.startswith("#"):
                k, v = line.strip().split("=", 1); conf[k] = v
        vals = [conf.get(f"axis_{a}_center") for a in ("leftx", "lefty", "rightx", "righty")]
        return "" if not any(vals) else "/".join(v or "0" for v in vals)
    except OSError:
        return ""


def zero_stick_centers():
    """Sample the sticks at rest and persist centres so they read 0. Raises on movement/failure."""
    proc = run_cmd(["/usr/local/bin/pocknix-input-calibration", "zero"], timeout=10)
    if proc is None:
        raise RuntimeError("pocknix-input-calibration failed to spawn")
    try:
        res = _json.loads((proc.stdout or "").strip().splitlines()[-1])
    except (ValueError, IndexError):
        raise RuntimeError(f"pocknix-input-calibration: bad output rc={proc.returncode}")
    if not res.get("ok"):
        raise RuntimeError(res.get("error", "calibration failed"))
    return res


def reset_stick_centers():
    proc = run_cmd(["/usr/local/bin/pocknix-input-calibration", "reset"], timeout=10)
    if proc is None or proc.returncode != 0:
        raise RuntimeError("pocknix-input-calibration reset failed")


def can_boot_android():
    proc = run_cmd(["/usr/local/bin/pocknix-boot-target", "status"], timeout=5)
    if proc is None or proc.returncode != 0:
        return False
    try:
        return bool(_json.loads((proc.stdout or "").strip().splitlines()[-1]).get("supported"))
    except (ValueError, IndexError):
        return False


def reboot_to_android():
    proc = run_cmd(["/usr/local/bin/pocknix-boot-target", "reboot-android"], timeout=10)
    if proc is None or proc.returncode != 0:
        raise RuntimeError("Failed to switch boot mode to Android")
