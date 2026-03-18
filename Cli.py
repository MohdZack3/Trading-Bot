import typer
from enum import Enum
from bot.client import BinanceClient
from bot.orders import summarize_order
from bot.validators import validate_order
from bot.logging_config import logger

app = typer.Typer()

class Side(str, Enum):
    BUY = "BUY"
    SELL = "SELL"

class OrderType(str, Enum):
    MARKET = "MARKET"
    LIMIT = "LIMIT"

@app.command()
def trade(
    symbol: str = typer.Argument(...),
    side: Side = typer.Argument(...),
    order_type: OrderType = typer.Argument(...),
    quantity: float = typer.Argument(...),
    price: float = typer.Option(None, "--price")
):
    try:
        # ✅ These variables MUST exist (they come from function params)
        validate_order(symbol, side.value, order_type.value, quantity, price)

        client = BinanceClient()
        order = client.place_order(
            symbol,
            side.value,
            order_type.value,
            quantity,
            price
        )

        summary = summarize_order(order)
        typer.echo(f"Order Summary: {summary}")
        logger.info(f"Order placed: {summary}")

    except Exception as e:
        typer.echo(f"Error: {e}")
        logger.error(f"Error: {e}")

if __name__ == "__main__":
    app()
