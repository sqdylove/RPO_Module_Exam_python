import logging
import os
import tempfile

# Использование кроссплатформенного пути для логов
LOG_DIR = os.path.join(tempfile.gettempdir(), "nexus_monitor_logs")
os.makedirs(LOG_DIR, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.FileHandler(f"{LOG_DIR}/app.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("nexus")