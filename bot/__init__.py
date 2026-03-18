from binance.client import Client
import os

class BinanceClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        # ✅ FIX: explicitly set testnet base URL
        self.client = Client(api_key, api_secret, testnet=True)


    