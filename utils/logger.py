import logging
from logging.handlers import RotatingFileHandler
from utils.config import LOGS_DIR

def get_logger(name: str = "test_logger"):
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    log_file = LOGS_DIR / "execution.log"
    handler = RotatingFileHandler(log_file, maxBytes=1_000_000, backupCount=3)
    fmt = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    handler.setFormatter(fmt)

    console = logging.StreamHandler()
    console.setFormatter(fmt)

    logger.addHandler(handler)
    logger.addHandler(console)

    return logger
