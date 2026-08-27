import logging
import os, sys
from datetime import datetime


LOG_DIR=os.path.join(os.getcwd(),"logs")

os.makedirs(LOG_DIR, exist_ok=True)

CURRENT_TIME_STAMP=f"{datetime.now().strftime('%Y-%m-%d-%H-%M-%S')}"

FILE_NAME=f"log_{CURRENT_TIME_STAMP}.log"

FILE_PATH=os.path.join(LOG_DIR, FILE_NAME)

logging.basicConfig(
    filename=FILE_PATH,
    filemode='a',
    level=logging.INFO,
    format="[%(asctime)s] - %(name)s - %(levelname)s - %(message)s",
    force=True)


# Create logger object
logger = logging.getLogger("ML_Project_Logger")