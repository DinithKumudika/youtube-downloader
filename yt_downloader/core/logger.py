import logging
import sys
from logging.handlers import TimedRotatingFileHandler

# Define the format for the log messages
LOG_FORMAT = "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
# Define the date format for the log messages
DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

def get_logger(name: str) -> logging.Logger:
    """
    Configures and returns a logger instance that writes to both the console and a file.

    Args:
        name (str): The name of the logger, typically __name__ of the calling module.

    Returns:
        logging.Logger: The configured logger instance.
    """

    # Create a logger
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Prevent the logger from propagating messages to the root logger
    logger.propagate = False

    # Create a formatter
    log_format = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # Create a handler for console output if one doesn't exist
    if not any(isinstance(h, logging.StreamHandler) for h in logger.handlers):
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(logging.Formatter(LOG_FORMAT, datefmt=DATE_FORMAT))
        logger.addHandler(console_handler)

    # Create a rotating file handler to create a new log file each day (keep up to 7 old log files)
    if not any(isinstance(h, TimedRotatingFileHandler) for h in logger.handlers):
        file_handler = TimedRotatingFileHandler("app.log", when="midnight", interval=1, backupCount=7, encoding="utf-8")
        file_handler.setFormatter(logging.Formatter(LOG_FORMAT, datefmt=DATE_FORMAT))
        logger.addHandler(file_handler)

    return logger