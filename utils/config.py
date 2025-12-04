import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

BASE_URL = "https://www.saucedemo.com/"

REPORTS_DIR = BASE_DIR / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"
LOGS_DIR = BASE_DIR / "logs"
DATOS_DIR = BASE_DIR / "datos"

for d in [REPORTS_DIR, SCREENSHOTS_DIR, LOGS_DIR]:
    os.makedirs(d, exist_ok=True)
