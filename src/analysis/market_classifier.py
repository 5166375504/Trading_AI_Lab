class MarketClassifier:
    """Clasifica el mercado usando el resultado del Market Interpreter."""

    def classify(self, market_analysis):
        market_state = market_analysis["market_state"]
        volatility = market_analysis["volatility"]
        trend_strength = market_analysis["trend_strength"]
        score = market_analysis["score"]

        if volatility == "high" and abs(score) < 35:
            return {
                "market_type": "high_volatility_unclear",
                "confidence": 60,
            }

        if market_state == "bullish_trend" and trend_strength == "strong":
            return {
                "market_type": "strong_bull_trend",
                "confidence": min(100, 70 + abs(score) // 2),
            }

        if market_state == "bearish_trend" and trend_strength == "strong":
            return {
                "market_type": "strong_bear_trend",
                "confidence": min(100, 70 + abs(score) // 2),
            }

        if market_state == "range":
            return {
                "market_type": "range",
                "confidence": 80,
            }

        return {
            "market_type": "unclear",
            "confidence": 40,
        }


if __name__ == "__main__":
    classifier = MarketClassifier()

    example = {
        "market_state": "bullish_trend",
        "volatility": "normal",
        "trend_strength": "strong",
        "score": 60,
    }

    print(classifier.classify(example))