from __future__ import annotations

import json
from dataclasses import asdict

from src.analysis.market_interpreter import MarketInterpreter
from src.analysis.confidence_index import ConfidenceIndex
from src.analysis.decision_engine import DecisionEngine
from src.analysis.guardian import Guardian
from src.analysis.technical_indicators import TechnicalIndicators

from src.ai.ai_council import AICouncil

from src.core.oanda_market_feed import OandaMarketFeed
from src.core.managers.risk_manager import RiskManager


class TradingPipeline:
    """
    Pipeline principal de Trading AI Lab.

    Flujo:

    OANDA Practice
        ->
    Velas reales
        ->
    Indicadores tecnicos
        ->
    MarketInterpreter
        ->
    ConfidenceIndex
        ->
    DecisionEngine
        ->
    Consejo IA
        ->
    Guardian
        ->
    Risk Manager

    EJECUCION REAL:
    DESHABILITADA.
    """

    def __init__(
        self,
        instrument="EUR_USD",
        granularity="M15",
        candle_count=200,
        risk_percent=0.50,
    ):
        self.instrument = instrument
        self.granularity = granularity
        self.candle_count = candle_count

        self.feed = OandaMarketFeed()

        self.market = MarketInterpreter()
        self.confidence = ConfidenceIndex()
        self.decision = DecisionEngine()

        self.council = AICouncil()
        self.guardian = Guardian()

        self.risk_manager = RiskManager(
            risk_percent=risk_percent
        )

    def analyze(
        self,
        spread_ok=False,
        news_clear=False,
        liquidity_ok=False,
        drawdown_ok=False,
    ):

        # 1. Obtener mercado real
        candles = self.feed.get_latest_candles(
            instrument=self.instrument,
            granularity=self.granularity,
            count=self.candle_count,
        )

        if len(candles) < 100:
            raise RuntimeError(
                "No hay suficientes velas reales "
                "para ejecutar el analisis."
            )

        # 2. Calcular indicadores reales
        indicators = TechnicalIndicators.calculate(
            candles
        )

        # 3. Interpretacion matematica
        market_result = self.market.interpret(
            price=indicators["price"],
            ema=indicators["ema20"],
            rsi=indicators["rsi14"],
            atr=indicators["atr14"],
            atr_average=indicators[
                "atr_average"
            ],
            adx=indicators["adx14"],
            plus_di=indicators[
                "plus_di14"
            ],
            minus_di=indicators[
                "minus_di14"
            ],
        )

        # 4. Indice de confianza
        confidence_result = (
            self.confidence.evaluate(
                direction=market_result[
                    "direction"
                ],
                momentum=market_result[
                    "momentum"
                ],
                volatility=market_result[
                    "volatility"
                ],
                trend_strength=market_result[
                    "trend_strength"
                ],
                market_state=market_result[
                    "market_state"
                ],
                score=market_result[
                    "score"
                ],
            )
        )

        # 5. Decision matematica
        decision_result = (
            self.decision.decide(
                market_result,
                confidence_result,
            )
        )

        # 6. Contexto estructurado para IA
        market_context = json.dumps(
            {
                "instrument": self.instrument,
                "granularity": (
                    self.granularity
                ),
                "indicators": indicators,
                "market": market_result,
                "confidence": (
                    confidence_result
                ),
                "engine_decision": (
                    decision_result
                ),
            },
            ensure_ascii=False,
            indent=2,
        )

        # 7. Consejo IA
        council_result = (
            self.council.evaluate(
                market_context=market_context,
                engine_decision=(
                    decision_result[
                        "decision"
                    ]
                ),
            )
        )

        # 8. Guardian
        guardian_result = (
            self.guardian.evaluate(
                decision_result=decision_result,
                council_status=(
                    council_result.final_status
                ),
                spread_ok=spread_ok,
                news_clear=news_clear,
                liquidity_ok=liquidity_ok,
                drawdown_ok=drawdown_ok,
            )
        )

        # 9. Risk Manager
        risk_result = (
            self.risk_manager.approve_trade(
                guardian_result
            )
        )

        # 10. Ejecucion SIEMPRE bloqueada
        execution = {
            "allowed": False,
            "orders_sent": 0,
            "reason": (
                "Ejecucion deshabilitada "
                "durante fase de laboratorio"
            ),
        }

        return {
            "source": {
                "broker": "OANDA",
                "instrument": self.instrument,
                "granularity": (
                    self.granularity
                ),
                "candles": len(candles),
            },
            "indicators": indicators,
            "market": market_result,
            "confidence": confidence_result,
            "decision": decision_result,
            "council": asdict(
                council_result
            ),
            "guardian": guardian_result,
            "risk": risk_result,
            "execution": execution,
        }


if __name__ == "__main__":
    pipeline = TradingPipeline()

    result = pipeline.analyze()

    print(
        json.dumps(
            result,
            indent=2,
            ensure_ascii=False,
        )
    )