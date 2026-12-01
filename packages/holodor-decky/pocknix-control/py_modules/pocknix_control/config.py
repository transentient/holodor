from .fan_curves import list_curves
from .modes import bypass_charging, can_boot_android, can_bypass_charging, download_inhibit_mode, fan_mode, lavd_mode, oled_idle_mode, power_mode, charge_limit, led_color, led_mode, stick_centers
from .steam import installed_games
from .turnip import list_turnip_drivers
from .tweaks import fex_profile_labels, load_fex_contract, load_tweaks


def build_config():
    fex_contract = load_fex_contract()
    return {
        "fanMode": fan_mode(),
        "fanCurves": list_curves(),
        "powerMode": power_mode(),
        "chargeLimit": charge_limit(),
        "bypassCharging": bypass_charging(),
        "canBypassCharging": can_bypass_charging(),
        "ledColor": led_color(),
        "ledMode": led_mode(),
        "stickCenters": stick_centers(),
        "canBootAndroid": can_boot_android(),
        "lavdMode": lavd_mode(),
        "downloadInhibitMode": download_inhibit_mode(),
        "oledIdleMode": oled_idle_mode(),
        "tweaks": load_tweaks(),
        "fexProfiles": fex_profile_labels(fex_contract),
        "turnipDrivers": list_turnip_drivers(),
        "installedGames": installed_games(),
    }
