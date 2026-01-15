from bot import BasicBot
from config import API_KEY, API_SECRET
from input_handler import parse_command
from logger import get_logger

logger = get_logger()

def main():
    print("\n🚀 Binance Futures Testnet Trading Bot")
    print("Type commands like:")
    print("BUY BTCUSDT 0.01 MARKET")
    print("SELL ETHUSDT 5 LIMIT 1800")
    print("Type EXIT to quit\n")

    bot = BasicBot(API_KEY, API_SECRET)

    while True:
        try:
            user_input = input(">> ").strip()

            if user_input.lower() == "exit":
                print("Shutting down bot.")
                break

            order_data = parse_command(user_input)

            result = bot.place_order(
                symbol=order_data["symbol"],
                side=order_data["side"],
                quantity=order_data["quantity"],
                order_type=order_data["type"],
                price=order_data.get("price")
            )

            print("\nOrder Result:")
            for key, value in result.items():
                print(f"{key}: {value}")

        except Exception as e:
            logger.error(str(e))
            print(f"Error: {e}")

if __name__ == "__main__":
    main()
