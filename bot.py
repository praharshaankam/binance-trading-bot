from orders import market_order, limit_order

class BasicBot:
    def __init__(self, api_key, api_secret):
        pass

    def place_order(self, symbol, side, quantity, order_type, price=None):
        if order_type == "MARKET":
            return market_order(symbol, side, quantity)
        elif order_type == "LIMIT":
            return limit_order(symbol, side, quantity, price)
        else:
            raise ValueError("Unsupported order type")
