class ConfidenceIndex:
    """
    Calcula un índice de confianza basado en múltiples evidencias.
    """

    def evaluate(
        self,
        direction,
        momentum,
        volatility,
        trend_strength,
        market_state,
        score,
    ):

        confidence = 50

        # Dirección
        if direction in ["bullish", "bearish"]:
            confidence += 10

        # Momentum
        if momentum in ["bullish", "bearish"]:
            confidence += 10

        # Fuerza de tendencia
        if trend_strength == "strong":
            confidence += 15

        # Estado del mercado
        if market_state in ["bullish_trend", "bearish_trend"]:
            confidence += 20
        elif market_state == "range":
            confidence -= 20

        # Calidad del score
        if abs(score) >= 50:
            confidence += 15
        elif abs(score) >= 30:
            confidence += 5

        confidence = max(0, min(confidence, 100))

        if confidence >= 80:
            quality = "HIGH"
            decision = "TRADE"

        elif confidence >= 60:
            quality = "MEDIUM"
            decision = "WATCH"

        else:
            quality = "LOW"
            decision = "NO TRADE"

        return {
            "confidence": confidence,
            "quality": quality,
            "decision": decision,
        }


if __name__ == "__main__":

    ci = ConfidenceIndex()

    result = ci.evaluate(
        direction="bullish",
        momentum="bullish",
        volatility="normal",
        trend_strength="strong",
        market_state="bullish_trend",
        score=60,
    )

    print(result)