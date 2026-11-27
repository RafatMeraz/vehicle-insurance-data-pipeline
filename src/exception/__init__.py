import sys
from src.logger import logging

def error_message_detail(error: Exception, details: sys) -> str:
    """
    Extracts details error information like file name,
    line number and the error message
    :param error: The exception that occurred
    :param details: the sys module to access traceback details.
    :return: A formatted error message string
    """
    _, _, exc_tb = details.exc_info()

    file_name = exc_tb.tb_frame.f_code.co_filename
    line_number = exc_tb.tb_lineno

    error_message = f"Error occurred in python script: [{file_name}] at line no:[{line_number}]: {str(error)}"

    logging.error(error_message)

    return error_message


class InsException(Exception):
    """
    Custom exception class for insurance project
    """
    def __init__(self, message: str, details: sys):
        super().__init__(message)
        self.message = error_message_detail(message, details)

    def __str__(self):
        return self.message
