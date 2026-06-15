import sys

from src.logger import logging
from src.exception import CustomException


try:
    logging.info("Entering try block")

    a = 1 / 0

except Exception as e:
    logging.info("Exception occurred")

    raise CustomException(e, sys)