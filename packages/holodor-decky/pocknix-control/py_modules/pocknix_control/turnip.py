import json
import os
import pathlib
import re
import shutil
import stat
import zipfile

SYSTEM_DIRS = (
    pathlib.Path("/usr/share/pocknix/turnip"),
    pathlib.Path("/usr/share/holodor/turnip"),
    pathlib.Path("/usr/share/armada/turnip"),
)
PRIMARY_USER_DIR = pathlib.Path("/home/deck/.local/share/holodor/turnip")
USER_DIRS = (
    PRIMARY_USER_DIR,
    pathlib.Path("/home/deck/.local/share/pocknix/turnip"),
    pathlib.Path("/home/deck/.local/share/armada/turnip"),
)
FLASH_DROPIN_DIR = pathlib.Path("/flash/turnip")
USER_PREFIX = "user:"
LIBRARY = "libvulkan_freedreno.so"
SAFE_FOLDER_NAME = re.compile(r"^[A-Za-z0-9_][A-Za-z0-9_.\- ]{0,98}$")
MAX_LIBRARY_SIZE = 256 * 1024 * 1024
DECK_UID = 1001
DECK_GID = 1001


def _chown_deck(path: pathlib.Path):
    if os.geteuid() != 0:
        return
    try:
        os.chown(path, DECK_UID, DECK_GID)
    except OSError:
        pass


def _ensure_primary_user_dir():
    if not pathlib.Path("/home/deck").is_dir():
        return
    try:
        for parent in (
            pathlib.Path("/home/deck/.local"),
            pathlib.Path("/home/deck/.local/share"),
            pathlib.Path("/home/deck/.local/share/holodor"),
            PRIMARY_USER_DIR,
        ):
            if not parent.exists():
                parent.mkdir(mode=0o755, exist_ok=True)
                _chown_deck(parent)
    except OSError:
        pass


def _read_regular(path: pathlib.Path, limit: int):
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW | os.O_CLOEXEC)
    except OSError:
        return None
    try:
        info = os.fstat(fd)
        if not stat.S_ISREG(info.st_mode) or info.st_size > limit:
            return None
        with os.fdopen(os.dup(fd), "rb") as f:
            return f.read(limit)
    except OSError:
        return None
    finally:
        os.close(fd)


def is_arm64_glibc(path: pathlib.Path) -> bool:
    """Verify ELF64 LSB aarch64 linked against glibc (libc.so.6), rejecting Android Bionic builds."""
    data = _read_regular(path, MAX_LIBRARY_SIZE)
    return (
        data is not None
        and len(data) >= 64
        and data[:5] == b"\x7fELF\x02"
        and data[18:20] == b"\xb7\x00"
        and b"libc.so.6\0" in data
    )


def _sanitize_stem(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_.\- ]+", "_", name.strip()).strip(". ")
    return cleaned[:80] or "custom-turnip"


def sync_dropin_drivers():
    """Auto-extract .zip Turnip packages and sync /flash/turnip folders into PRIMARY_USER_DIR."""
    _ensure_primary_user_dir()
    if not PRIMARY_USER_DIR.is_dir():
        return

    # 1. Extract any .zip archives found in USER_DIRS or /flash/turnip
    scan_dirs = [d for d in (*USER_DIRS, FLASH_DROPIN_DIR) if d.is_dir()]
    for scan_dir in scan_dirs:
        try:
            entries = sorted(scan_dir.iterdir())
        except OSError:
            continue
        for entry in entries:
            if entry.is_file() and entry.suffix.lower() == ".zip":
                stem = _sanitize_stem(entry.stem)
                if not SAFE_FOLDER_NAME.fullmatch(stem):
                    continue
                dest_dir = PRIMARY_USER_DIR / stem
                dest_lib = dest_dir / LIBRARY
                try:
                    zip_mtime = entry.stat().st_mtime
                    if dest_lib.is_file() and dest_lib.stat().st_mtime >= zip_mtime:
                        continue
                except OSError:
                    continue
                _extract_driver_zip(entry, dest_dir)

    # 2. Sync any unzipped folders placed in /flash/turnip/<name>/
    if FLASH_DROPIN_DIR.is_dir():
        try:
            flash_entries = sorted(FLASH_DROPIN_DIR.iterdir())
        except OSError:
            flash_entries = []
        for entry in flash_entries:
            if not entry.is_dir():
                continue
            name = _sanitize_stem(entry.name)
            if not SAFE_FOLDER_NAME.fullmatch(name):
                continue
            src_lib = entry / LIBRARY
            if not is_arm64_glibc(src_lib):
                continue
            dest_dir = PRIMARY_USER_DIR / name
            dest_lib = dest_dir / LIBRARY
            try:
                if dest_lib.is_file() and dest_lib.stat().st_mtime >= src_lib.stat().st_mtime:
                    continue
                dest_dir.mkdir(mode=0o755, parents=True, exist_ok=True)
                _chown_deck(dest_dir)
                shutil.copy2(src_lib, dest_lib)
                os.chmod(dest_lib, 0o755)
                _chown_deck(dest_lib)
                for meta_name in ("meta.json", "variant.json"):
                    src_meta = entry / meta_name
                    if src_meta.is_file():
                        dst_meta = dest_dir / meta_name
                        shutil.copy2(src_meta, dst_meta)
                        _chown_deck(dst_meta)
            except OSError:
                pass


def _extract_driver_zip(zip_path: pathlib.Path, dest_dir: pathlib.Path):
    try:
        with zipfile.ZipFile(zip_path, "r") as zf:
            lib_member = None
            meta_member = None
            for info in zf.infolist():
                if info.is_dir():
                    continue
                base = pathlib.PurePosixPath(info.filename).name
                if base == LIBRARY and info.file_size <= MAX_LIBRARY_SIZE:
                    lib_member = info
                elif base in ("meta.json", "variant.json") and info.file_size <= 65536:
                    meta_member = info
            if not lib_member:
                return
            dest_dir.mkdir(mode=0o755, parents=True, exist_ok=True)
            _chown_deck(dest_dir)
            tmp_lib = dest_dir / f".{LIBRARY}.tmp"
            with zf.open(lib_member) as src, tmp_lib.open("wb") as dst:
                shutil.copyfileobj(src, dst)
            os.chmod(tmp_lib, 0o755)
            if not is_arm64_glibc(tmp_lib):
                tmp_lib.unlink(missing_ok=True)
                try:
                    dest_dir.rmdir()
                except OSError:
                    pass
                return
            dest_lib = dest_dir / LIBRARY
            os.replace(tmp_lib, dest_lib)
            _chown_deck(dest_lib)
            if meta_member:
                dest_meta = dest_dir / "meta.json"
                with zf.open(meta_member) as src, dest_meta.open("wb") as dst:
                    shutil.copyfileobj(src, dst)
                _chown_deck(dest_meta)
    except (OSError, zipfile.BadZipFile):
        pass


def _find_system_variant_lib(variant_dir: pathlib.Path):
    for candidate in (variant_dir / "aarch64" / LIBRARY, variant_dir / LIBRARY):
        if is_arm64_glibc(candidate):
            return candidate
    return None


def list_turnip_drivers():
    sync_dropin_drivers()
    drivers = [{"id": "", "label": "System default", "version": ""}]
    seen_system = set()

    for sys_dir in SYSTEM_DIRS:
        if not sys_dir.is_dir():
            continue
        for variant_json in sorted(sys_dir.glob("*/variant.json")):
            name = variant_json.parent.name
            if name in ("default", "stable") or name in seen_system:
                continue
            if not SAFE_FOLDER_NAME.fullmatch(name):
                continue
            if not _find_system_variant_lib(variant_json.parent):
                continue
            try:
                info = json.loads(variant_json.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                info = {}
            label = str(info.get("label") or name)
            version = str(info.get("version") or "")
            display = f"{label} ({version})" if version and version not in label else label
            drivers.append({"id": name, "label": display, "version": version})
            seen_system.add(name)

    seen_user = set()
    for udir in USER_DIRS:
        if not udir.is_dir():
            continue
        for lib_path in sorted(udir.glob(f"*/{LIBRARY}")):
            name = lib_path.parent.name
            if name in seen_user or not SAFE_FOLDER_NAME.fullmatch(name):
                continue
            if not is_arm64_glibc(lib_path):
                continue
            label = name
            version = ""
            for meta_file in ("meta.json", "variant.json"):
                raw = _read_regular(lib_path.parent / meta_file, 65536)
                if not raw:
                    continue
                try:
                    meta = json.loads(raw.decode("utf-8", errors="replace"))
                    label = str(meta.get("name") or meta.get("label") or name)
                    version = str(meta.get("driverVersion") or meta.get("version") or meta.get("mesaVersion") or "")
                    break
                except (ValueError, AttributeError):
                    pass
            display = f"{label} ({version})" if version and version not in label else label
            drivers.append({"id": USER_PREFIX + name, "label": display, "version": version})
            seen_user.add(name)

    return drivers
