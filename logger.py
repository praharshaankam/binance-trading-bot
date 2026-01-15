import logging

def get_logger():
    logger = logging.getLogger("TradingBot")
    logger.setLevel(logging.INFO)

    file_handler = logging.FileHandler("bot.log")
    formatter = logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    file_handler.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(file_handler)

    return logger
