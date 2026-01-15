from binance_api import BinanceAPI

api = BinanceAPI()

def market_order(symbol, side, quantity):
    return api.place_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=quantity
    )

def limit_order(symbol, side, quantity, price):
    return api.place_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=quantity,
        price=price,
        timeInForce="GTC"
    )
