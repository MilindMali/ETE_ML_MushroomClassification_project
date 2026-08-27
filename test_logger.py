from src.logger import logger

logger.info("This is an info message")
logger.warning("This is a warning message")
logger.error("This is an error message")

try:
    x = 10 / 0
except Exception:
    logger.exception("Something went wrong")