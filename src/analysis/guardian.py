class Guardian:
    """
    Ultimo filtro deterministico de seguridad antes de permitir
    que una operacion avance al Risk Manager.

    Guardian NO ejecuta ordenes.

    Requiere:
    - Decision valida del motor.
    - Aprobacion previa del Consejo IA.
    - Spread aceptable.
    - Sin bloqueo por noticias.
    - Liquidez suficiente.
    - Drawdown dentro de limites.

    Ante duda o dato faltante: BLOQUEA.
    """

    ALLOWED_DECISIONS = {"BUY", "SELL"}

    def evaluate(
        self,
        decision_result,
        council_status,
        spread_ok,
        news_clear,
        liquidity_ok,
        drawdown_ok,
    ):
        if not isinstance(decision_result, dict):
            return self._blocked(
                reason="Decision del motor invalida",
                confidence=0,
            )

        decision = str(
            decision_result.get("decision", "NO TRADE")
        ).upper().strip()

        confidence = decision_result.get("confidence", 0)

        # 1. El motor no propone operacion
        if decision == "NO TRADE":
            return self._blocked(
                reason=decision_result.get(
                    "reason",
                    "El motor no propone operacion",
                ),
                confidence=confidence,
            )

        # 2. Solo BUY o SELL son decisiones operables
        if decision not in self.ALLOWED_DECISIONS:
            return self._blocked(
                reason="Decision no reconocida",
                confidence=confidence,
            )

        # 3. El Consejo IA debe haber enviado explicitamente
        #    el candidato a Guardian.
        if council_status != "CANDIDATO_PARA_GUARDIAN":
            return self._blocked(
                reason=(
                    "Consejo IA no autorizo el avance "
                    "hacia Guardian"
                ),
                confidence=confidence,
            )

        # 4. Filtros deterministas
        if spread_ok is not True:
            return self._blocked(
                reason="Spread demasiado alto o no verificado",
                confidence=confidence,
            )

        if news_clear is not True:
            return self._blocked(
                reason="Noticias no verificadas o evento critico cercano",
                confidence=confidence,
            )

        if liquidity_ok is not True:
            return self._blocked(
                reason="Liquidez insuficiente o no verificada",
                confidence=confidence,
            )

        if drawdown_ok is not True:
            return self._blocked(
                reason="Limite de drawdown alcanzado o no verificado",
                confidence=confidence,
            )

        # Guardian solo autoriza avanzar al Risk Manager.
        # Todavia NO significa ejecutar una orden.
        return {
            "approved": True,
            "final_decision": decision,
            "reason": "Guardian autoriza evaluacion de riesgo",
            "confidence": confidence,
            "next_stage": "RISK_MANAGER",
        }

    @staticmethod
    def _blocked(reason, confidence=0):
        return {
            "approved": False,
            "final_decision": "NO TRADE",
            "reason": reason,
            "confidence": confidence,
            "next_stage": "STOP",
        }


if __name__ == "__main__":
    guardian = Guardian()

    test_decision = {
        "decision": "BUY",
        "reason": "Prueba interna",
        "confidence": 90,
    }

    result = guardian.evaluate(
        decision_result=test_decision,
        council_status="CANDIDATO_PARA_GUARDIAN",
        spread_ok=True,
        news_clear=True,
        liquidity_ok=True,
        drawdown_ok=True,
    )

    print(result)