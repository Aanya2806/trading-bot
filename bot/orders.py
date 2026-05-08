import logging

def place_order(symbol, side, order_type, quantity, price=None):

    logging.info(f"Order Request: {symbol} {side} {order_type}")

    response = {
        "orderId": 123456,
        "status": "FILLED",
        "executedQty": quantity,
        "avgPrice": price if price else "MARKET PRICE"
    }

    logging.info(f"Order Response: {response}")

    return response