from binance.client import Client
from config import API_KEY, API_SECRET, BASE_URL
from logger import get_logger

logger = get_logger()

class BinanceAPI:
    def __init__(self):
        self.client = Client(API_KEY, API_SECRET)
        self.client.FUTURES_URL = BASE_URL

    def place_order(self, **kwargs):
        try:
            logger.info(f"Request: {kwargs}")
            response = self.client.futures_create_order(**kwargs)
            logger.info(f"Response: {response}")
            return response
        except Exception as e:
            logger.error(str(e))
            raise
