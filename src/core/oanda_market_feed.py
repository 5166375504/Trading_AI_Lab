from __future__ import annotations

from src.brokers.oanda_client import OandaClient


class OandaMarketFeed:
    """
    Fuente de datos OANDA para Trading AI Lab.

    SOLO LECTURA.
    No crea, modifica ni ejecuta ordenes.
    """

    def __init__(self) -> None:
        self.client = OandaClient()

    def get_latest_candles(
        self,
        instrument: str = "EUR_USD",
        granularity: str = "M15",
        count: int = 100,
    ) -> list[dict]:

        candles = self.client.get_candles(
            instrument=instrument,
            granularity=granularity,
            count=count,
        )

        normalized = []

        for candle in candles:

            # OANDA v20 devuelve objetos Candlestick
            if not candle.complete:
                continue

            if candle.mid is None:
                continue

            normalized.append(
                {
                    "time": str(candle.time),
                    "open": float(candle.mid.o),
                    "high": float(candle.mid.h),
                    "low": float(candle.mid.l),
                    "close": float(candle.mid.c),
                    "volume": int(candle.volume),
                }
            )

        return normalized


if __name__ == "__main__":

    print("=== TEST OANDA MARKET FEED ===")
    print("MODO: SOLO LECTURA")

    feed = OandaMarketFeed()

    candles = feed.get_latest_candles(
        instrument="EUR_USD",
        granularity="M15",
        count=5,
    )

    print("VELAS VALIDAS:", len(candles))

    for candle in candles:
        print(candle)