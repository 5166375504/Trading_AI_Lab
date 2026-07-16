class Guardian:
    """
    Último filtro de seguridad antes de permitir una operación.
    """

    def evaluate(
        self,
        decision_result,
        spread_ok,
        news_clear,
        liquidity_ok,
        drawdown_ok,
    ):
        decision = decision_result["decision"]
        confidence = decision_result["confidence"]

        if decision == "NO TRADE":
            return {
                "approved": False,
                "final_decision": "NO TRADE",
                "reason": decision_result["reason"],
                "confidence": confidence,
            }

        if not spread_ok:
            return {
                "approved": False,
                "final_decision": "NO TRADE",
                "reason": "Spread demasiado alto",
                "confidence": confidence,
            }

        if not news_clear:
            return {
                "approved": False,
                "final_decision": "NO TRADE",
                "reason": "Noticia crítica cercana",
                "confidence": confidence,
            }

        if not liquidity_ok:
            return {
                "approved": False,
                "final_decision": "NO TRADE",
                "reason": "Liquidez insuficiente",
                "confidence": confidence,
            }

        if not drawdown_ok:
            return {
                "approved": False,
                "final_decision": "NO TRADE",
                "reason": "Límite de drawdown alcanzado",
                "confidence": confidence,
            }

        return {
            "approved": True,
            "final_decision": decision,
            "reason": "Operación aprobada por Guardian",
            "confidence": confidence,
        }


if __name__ == "__main__":
    guardian = Guardian()

    buy_decision = {
        "decision": "BUY",
        "reason": "Tendencia alcista confirmada",
        "confidence": 100,
    }

    approved_result = guardian.evaluate(
        decision_result=buy_decision,
        spread_ok=True,
        news_clear=True,
        liquidity_ok=True,
        drawdown_ok=True,
    )

    blocked_result = guardian.evaluate(
        decision_result=buy_decision,
        spread_ok=True,
        news_clear=False,
        liquidity_ok=True,
        drawdown_ok=True,
    )

    print("ESCENARIO APROBADO")
    print(approved_result)

    print()

    print("ESCENARIO BLOQUEADO")
    print(blocked_result)