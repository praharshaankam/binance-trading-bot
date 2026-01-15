def validate_symbol(symbol):
    return symbol.endswith("USDT")

def validate_quantity(qty):
    return qty > 0
