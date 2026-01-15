from utils import validate_symbol, validate_quantity

def parse_command(cmd):
    parts = cmd.split()

    if len(parts) < 4:
        raise ValueError("Invalid command format")

    side = parts[0].upper()
    symbol = parts[1].upper()
    quantity = float(parts[2])
    order_type = parts[3].upper()

    if not validate_symbol(symbol):
        raise ValueError("Invalid symbol")

    if not validate_quantity(quantity):
        raise ValueError("Invalid quantity")

    data = {
        "side": side,
        "symbol": symbol,
        "quantity": quantity,
        "type": order_type
    }

    if order_type == "LIMIT":
        data["price"] = float(parts[4])

    return data
