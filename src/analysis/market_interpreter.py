class MarketInterpreter:
    """Interpreta indicadores y describe el estado general del mercado."""

    def interpret(
        self,
        price,
        ema,
        rsi,
        atr,
        atr_average,
        adx,
        plus_di,
        minus_di,
    ):
        interpretation = {
            "direction": "neutral",
            "momentum": "neutral",
            "volatility": "normal",
            "trend_strength": "weak",
            "market_state": "unclear",
            "score": 0,
        }

        score = 0

        # 1. Dirección: compara el precio con la EMA.
        if price > ema:
            interpretation["direction"] = "bullish"
            score += 20
        elif price < ema:
            interpretation["direction"] = "bearish"
            score -= 20

        # 2. Momentum: interpreta el RSI.
        if 55 <= rsi <= 70:
            interpretation["momentum"] = "bullish"
            score += 15
        elif 30 <= rsi <= 45:
            interpretation["momentum"] = "bearish"
            score -= 15
        elif rsi > 70:
            interpretation["momentum"] = "overbought"
        elif rsi < 30:
            interpretation["momentum"] = "oversold"

        # 3. Volatilidad: compara el ATR actual con su promedio.
        if atr_average > 0:
            atr_ratio = atr / atr_average

            if atr_ratio > 1.5:
                interpretation["volatility"] = "high"
            elif atr_ratio < 0.7:
                interpretation["volatility"] = "low"

        # 4. Fuerza de tendencia: utiliza ADX y los indicadores direccionales.
        if adx >= 25:
            interpretation["trend_strength"] = "strong"

            if plus_di > minus_di:
                score += 25
            elif minus_di > plus_di:
                score -= 25

        # 5. Clasificación preliminar del mercado.
        if adx < 20:
            interpretation["market_state"] = "range"
        elif score >= 35:
            interpretation["market_state"] = "bullish_trend"
        elif score <= -35:
            interpretation["market_state"] = "bearish_trend"

        interpretation["score"] = score

        return interpretation


if __name__ == "__main__":
    interpreter = MarketInterpreter()

    bullish_result = interpreter.interpret(
        price=1.1050,
        ema=1.1000,
        rsi=62.0,
        atr=0.0014,
        atr_average=0.0012,
        adx=31.0,
        plus_di=28.0,
        minus_di=14.0,
    )

    bearish_result = interpreter.interpret(
        price=1.0900,
        ema=1.1000,
        rsi=38.0,
        atr=0.0018,
        atr_average=0.0011,
        adx=34.0,
        plus_di=12.0,
        minus_di=30.0,
    )

    print("ESCENARIO ALCISTA")
    print(bullish_result)

    print()

    print("ESCENARIO BAJISTA")
    print(bearish_result)