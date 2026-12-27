"""Check the scraper heartbeat without importing the HTTP or database clients."""

from pathlib import Path
import tempfile
import time

HEALTH_FILE = Path(tempfile.gettempdir()) / "web-metrics-scraper-health"
HEALTH_TIMEOUT = 180


def heartbeat_is_fresh(path, timeout):
    try:
        age = time.time() - path.stat().st_mtime
    except OSError:
        return False
    return 0 <= age <= timeout


if __name__ == "__main__":
    raise SystemExit(0 if heartbeat_is_fresh(HEALTH_FILE, HEALTH_TIMEOUT) else 1)
