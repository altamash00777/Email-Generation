from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
GENERATED_EMAILS_DIR = BASE_DIR / "generated_emails"
LOGS_DIR = BASE_DIR / "logs"
DATABASE_DIR = BASE_DIR / "database"
TEMPLATES_DIR = BASE_DIR / "templates"

DATABASE_PATH = DATABASE_DIR / "campaign.db"