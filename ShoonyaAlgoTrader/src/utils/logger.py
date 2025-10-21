import logging
import os
from logging.handlers import RotatingFileHandler


def get_logger(name, file='logs/execution.log'):
    os.makedirs(os.path.dirname(file), exist_ok=True)
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = RotatingFileHandler(file, maxBytes=5_000_000, backupCount=2)
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger
