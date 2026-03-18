from binance.client import Client
import os
import time

class BinanceClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        self.client = Client(api_key, api_secret, testnet=True)

        

    def place_order(self, symbol, side, order_type, quantity, price=None):
        try:
            order = None

            # ✅ Place order
            if order_type == "MARKET":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="MARKET",
                    quantity=quantity
                )

            elif order_type == "LIMIT":
                order = self.client.futures_create_order(
                    symbol=symbol,
                    side=side,
                    type="LIMIT",
                    timeInForce="GTC",
                    quantity=quantity,
                    price=price
                )

            # ✅ IMPORTANT: print for BOTH types
            print("RAW ORDER RESPONSE:", order)

            # ✅ IMPORTANT: check for failure
            if not order or "orderId" not in order:
                raise RuntimeError(f"Order failed response: {order}")

            # ✅ Wait
            time.sleep(2)

            # ✅ Fetch updated order
            order_status = self.client.futures_get_order(
                symbol=symbol,
                orderId=order["orderId"]
            )

            return order_status

        except Exception as e:
            raise RuntimeError(f"Order failed: {e}")