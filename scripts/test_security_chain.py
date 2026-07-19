from src.analysis.guardian import Guardian
from src.core.managers.risk_manager import RiskManager


guardian = Guardian()
risk = RiskManager(risk_percent=0.50)


def run_test(
    name,
    decision,
    council_status,
    spread_ok=True,
    news_clear=True,
    liquidity_ok=True,
    drawdown_ok=True,
):
    decision_result = {
        "decision": decision,
        "reason": "Prueba automatica",
        "confidence": 90,
    }

    guardian_result = guardian.evaluate(
        decision_result=decision_result,
        council_status=council_status,
        spread_ok=spread_ok,
        news_clear=news_clear,
        liquidity_ok=liquidity_ok,
        drawdown_ok=drawdown_ok,
    )

    risk_result = risk.approve_trade(
        guardian_result
    )

    print()
    print("=" * 60)
    print(name)
    print("GUARDIAN:", guardian_result)
    print("RISK:", risk_result)


run_test(
    name="TEST 1 - Consejo dice SIN OPERACION",
    decision="BUY",
    council_status="SIN_OPERACION",
)

run_test(
    name="TEST 2 - Consejo candidato pero noticias bloqueadas",
    decision="BUY",
    council_status="CANDIDATO_PARA_GUARDIAN",
    news_clear=False,
)

run_test(
    name="TEST 3 - Drawdown bloqueado",
    decision="SELL",
    council_status="CANDIDATO_PARA_GUARDIAN",
    drawdown_ok=False,
)

run_test(
    name="TEST 4 - NO TRADE del motor",
    decision="NO TRADE",
    council_status="CANDIDATO_PARA_GUARDIAN",
)

run_test(
    name="TEST 5 - Todos los filtros pasan",
    decision="BUY",
    council_status="CANDIDATO_PARA_GUARDIAN",
)