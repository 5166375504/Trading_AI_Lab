from src.analysis.market_interpreter import MarketInterpreter
from src.analysis.confidence_index import ConfidenceIndex
from src.analysis.decision_engine import DecisionEngine
from src.analysis.guardian import Guardian


class TradingPipeline:
    """
    Orquesta todo el proceso de análisis antes de operar.
    """

    def __init__(self):
        self.market = MarketInterpreter()
        self.confidence = ConfidenceIndex()
        self.decision = DecisionEngine()
        self.guardian = Guardian()

    def analyze(self):

        market_result = self.market.interpret(
            price=1.1050,
            ema=1.1000,
            rsi=62,
            atr=0.0014,
            atr_average=0.0012,
            adx=31,
            plus_di=28,
            minus_di=14,
        )

        confidence_result = self.confidence.evaluate(
            direction=market_result["direction"],
            momentum=market_result["momentum"],
            volatility=market_result["volatility"],
            trend_strength=market_result["trend_strength"],
            market_state=market_result["market_state"],
            score=market_result["score"],
        )

        decision_result = self.decision.decide(
            market_result,
            confidence_result,
        )

        guardian_result = self.guardian.evaluate(
            decision_result,
            spread_ok=True,
            news_clear=True,
            liquidity_ok=True,
            drawdown_ok=True,
        )

        return {
            "market": market_result,
            "confidence": confidence_result,
            "decision": decision_result,
            "guardian": guardian_result,
        }


if __name__ == "__main__":

    pipeline = TradingPipeline()

    result = pipeline.analyze()

    print(result)