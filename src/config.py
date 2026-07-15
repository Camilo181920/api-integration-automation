from pathlib import Path

# ==========================
# Base paths
# ==========================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = DATA_DIR / "output"

LOGS_DIR = BASE_DIR / "logs"

# ==========================
# External API
# ==========================

API_BASE_URL = "https://jsonplaceholder.typicode.com"

USERS_ENDPOINT = "/users"

REQUEST_TIMEOUT = 10

# ==========================
# Output files
# ==========================

OUTPUT_FILE = OUTPUT_DIR / "customers.json"

LOG_FILE = LOGS_DIR / "app.log"
