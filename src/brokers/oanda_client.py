import os

import v20
from dotenv import load_dotenv


load_dotenv()


class OandaClient:
    def __init__(self) -> None:
        token = os.getenv("OANDA_API_TOKEN")
        environment = os.getenv("OANDA_ENVIRONMENT", "practice")

        if not token:
            raise ValueError("Falta OANDA_API_TOKEN en el archivo .env")

        hostname = (
            "api-fxpractice.oanda.com"
            if environment == "practice"
            else "api-fxtrade.oanda.com"
        )

        self.api = v20.Context(
            hostname=hostname,
            port=443,
            ssl=True,
            token=token,
        )

    def get_candles(
        self,
        instrument: str,
        granularity: str = "M15",
        count: int = 100,
    ):
        response = self.api.instrument.candles(
            instrument,
            granularity=granularity,
            count=count,
            price="M",
        )

        return response.body.get("candles", [])