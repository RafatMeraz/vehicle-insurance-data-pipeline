import sys

from src.exception import InsException
from src.logger import logging

if __name__ == "__main__":
    try:
        a = 1 + 'Z'
    except Exception as e:
        logging.info(e)
        raise InsException(e, sys) from e