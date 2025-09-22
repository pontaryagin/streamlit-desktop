from pathlib import Path
import os
import json
from typing import Any


def get_cache_dir(app_name: str = "streamlit-desktop") -> str:
    """Return a per-user cache directory path, creating it if necessary.

    Preference order:
    1. %LOCALAPPDATA%/<app_name>/cache (Windows preferred)
    2. ~/.cache/<app_name>
    3. ./ .cache (fallback)
    """
    # Use LOCALAPPDATA when available (Windows standard). Fallback to ~/.cache
    localappdata = os.environ.get("LOCALAPPDATA")
    if localappdata:
        p = Path(localappdata) / app_name / "cache"
    else:
        p = Path.home() / ".cache" / app_name

    try:
        p.mkdir(parents=True, exist_ok=True)
    except OSError:
        # Last resort: use current working directory
        p = Path.cwd() / ".cache"
        try:
            p.mkdir(parents=True, exist_ok=True)
        except OSError:
            return str(Path.cwd())

    # return an absolute, resolved path to the actual physical location
    try:
        return str(p.resolve())
    except Exception:
        return str(p.absolute())


def write_json_cache(name: str, data: Any, app_name: str = "streamlit-desktop") -> str:
    cache_dir = Path(get_cache_dir(app_name))
    path = cache_dir / f"{name}.json"
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return str(path)


def read_json_cache(name: str, app_name: str = "streamlit-desktop") -> Any:
    cache_dir = Path(get_cache_dir(app_name))
    path = cache_dir / f"{name}.json"
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))
