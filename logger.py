import logging
from logging.handlers import RotatingFileHandler
import os

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

def setup_logger():
    logger = logging.getLogger("job_scraper")
    logger.setLevel(logging.INFO)

    # 🔁 Rotating log (max 5MB, keep 3 backups)
    file_handler = RotatingFileHandler(
        os.path.join(LOG_DIR, "scraper.log"),
        maxBytes=5*1024*1024,
        backupCount=3
    )

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s"
    )

    file_handler.setFormatter(formatter)

    # Avoid duplicate handlers
    if not logger.handlers:
        logger.addHandler(file_handler)

    return logger