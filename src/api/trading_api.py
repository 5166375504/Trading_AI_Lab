from fastapi import FastAPI
from pydantic import BaseModel

from src.core.trading_pipeline import TradingPipeline


app = FastAPI(title="Trading AI Lab API")


class AnalyzeRequest(BaseModel):
    message: str
    chat_id: str | int | None = None


@app.get("/health")
def health() -> dict:
    return {
        "status": "ok",
        "service": "Trading AI Lab API",
    }


@app.post("/analyze")
def analyze(request: AnalyzeRequest) -> dict:
    message = request.message.strip().upper()

    supported_symbols = [
        "EURUSD",
        "BTCUSD",
        "XAUUSD",
    ]

    symbol = None

    for candidate in supported_symbols:
        if candidate in message:
            symbol = candidate
            break

    if symbol is None:
        return {
            "ok": False,
            "received_message": request.message,
            "chat_id": request.chat_id,
            "error": (
                "Símbolo no reconocido. "
                "Usa EURUSD, BTCUSD o XAUUSD."
            ),
        }

    pipeline = TradingPipeline()
    result = pipeline.analyze()

    return {
        "ok": True,
        "received_message": request.message,
        "chat_id": request.chat_id,
        "symbol": symbol,
        "analysis": result,
    }