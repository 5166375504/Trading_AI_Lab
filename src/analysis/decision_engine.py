class DecisionEngine:
    """
    Convierte la interpretación del mercado y el nivel de confianza
    en una decisión preliminar: BUY, SELL o NO TRADE.
    """

    def decide(self, market_analysis, confidence_result):
        market_state = market_analysis["market_state"]
        score = market_analysis["score"]

        confidence = confidence_result["confidence"]
        confidence_decision = confidence_result["decision"]

        # Si la confianza no autoriza continuar, no operamos.
        if confidence_decision != "TRADE":
            return {
                "decision": "NO TRADE",
                "reason": "Confianza insuficiente",
                "confidence": confidence,
            }

        # Señal alcista
        if market_state == "bullish_trend" and score >= 35:
            return {
                "decision": "BUY",
                "reason": "Tendencia alcista confirmada",
                "confidence": confidence,
            }

        # Señal bajista
        if market_state == "bearish_trend" and score <= -35:
            return {
                "decision": "SELL",
                "reason": "Tendencia bajista confirmada",
                "confidence": confidence,
            }

        # Cualquier escenario ambiguo se descarta.
        return {
            "decision": "NO TRADE",
            "reason": "Mercado sin confirmación suficiente",
            "confidence": confidence,
        }


if __name__ == "__main__":
    engine = DecisionEngine()

    bullish_market = {
        "market_state": "bullish_trend",
        "score": 60,
    }

    bullish_confidence = {
        "confidence": 100,
        "quality": "HIGH",
        "decision": "TRADE",
    }

    bearish_market = {
        "market_state": "bearish_trend",
        "score": -60,
    }

    bearish_confidence = {
        "confidence": 100,
        "quality": "HIGH",
        "decision": "TRADE",
    }

    weak_market = {
        "market_state": "unclear",
        "score": 10,
    }

    weak_confidence = {
        "confidence": 45,
        "quality": "LOW",
        "decision": "NO TRADE",
    }

    print("ESCENARIO ALCISTA")
    print(engine.decide(bullish_market, bullish_confidence))

    print()

    print("ESCENARIO BAJISTA")
    print(engine.decide(bearish_market, bearish_confidence))

    print()

    print("ESCENARIO DÉBIL")
    print(engine.decide(weak_market, weak_confidence))