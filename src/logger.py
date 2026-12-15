import logging
from datetime import datetime
import os


## logg folder
LOGS_DIR = os.path.join(os.getcwd(), 'logs')
os.makedirs(LOGS_DIR, exist_ok=True)

## logg file creation
LOG_FILE = f'{datetime.now().strftime("%Y-%m-%d_%H-%M-%S")}.log'
LOG_FILE_PATH = os.path.join(LOGS_DIR, LOG_FILE) 

logging.basicConfig(
    filename=LOG_FILE_PATH,
    level=logging.INFO,
    format='[%(asctime)s] %(lineno)d - %(levelname)s - %(message)s'
)

def get_logger(name:str = __name__):
    
    logger = logging.getLogger(name)

    if not logger.handlers:
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.INFO)
        formatter = logging.Formatter('[%(asctime)s] %(lineno)d - %(levelname)s - %(message)s')
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    return logger


if __name__ == "__main__":
    logger = get_logger(__name__)
    logger.info("Logger initialized successfully.")
    