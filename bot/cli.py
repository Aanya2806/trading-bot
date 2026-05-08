import argparse

from bot.validators import validate_side
from bot.orders import place_order


parser = argparse.ArgumentParser()

parser.add_argument("--symbol")
parser.add_argument("--side")
parser.add_argument("--type")
parser.add_argument("--quantity", type=float)
parser.add_argument("--price", type=float)

args = parser.parse_args()


try:

    validate_side(args.side)

    if args.type == "LIMIT" and args.price is None:
        raise ValueError("LIMIT order requires price")

    response = place_order(
        symbol=args.symbol,
        side=args.side,
        order_type=args.type,
        quantity=args.quantity,
        price=args.price
    )

    print("\n===== ORDER RESPONSE =====")

    print("Order ID:", response["orderId"])
    print("Status:", response["status"])
    print("Executed Quantity:", response["executedQty"])
    print("Average Price:", response["avgPrice"])

    print("\nOrder placed successfully!")

except Exception as e:

    print("Error:", e)