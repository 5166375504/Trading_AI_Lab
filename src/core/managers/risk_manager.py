class RiskManager:
    """
    Calcula cuánto capital puede arriesgarse y el tamaño aproximado
    de la posición antes de enviar una orden.
    """

    def __init__(self, risk_percent=1.0):
        if risk_percent <= 0 or risk_percent > 1:
            raise ValueError(
                "El riesgo por operación debe estar entre 0 y 1%."
            )

        self.risk_percent = risk_percent

    def calculate_risk_amount(self, account_balance):
        if account_balance <= 0:
            raise ValueError("El balance debe ser mayor que cero.")

        return account_balance * (self.risk_percent / 100)

    def calculate_position_size(
        self,
        account_balance,
        stop_distance_pips,
        pip_value_per_unit,
    ):
        if stop_distance_pips <= 0:
            raise ValueError(
                "La distancia del stop debe ser mayor que cero."
            )

        if pip_value_per_unit <= 0:
            raise ValueError(
                "El valor del pip debe ser mayor que cero."
            )

        risk_amount = self.calculate_risk_amount(account_balance)

        position_units = risk_amount / (
            stop_distance_pips * pip_value_per_unit
        )

        return {
            "account_balance": account_balance,
            "risk_percent": self.risk_percent,
            "risk_amount": round(risk_amount, 2),
            "stop_distance_pips": stop_distance_pips,
            "position_units": round(position_units),
        }

    def approve_trade(self, guardian_result):
        if not guardian_result["approved"]:
            return {
                "approved": False,
                "reason": guardian_result["reason"],
            }

        return {
            "approved": True,
            "reason": "Riesgo autorizado para cálculo de posición.",
        }


if __name__ == "__main__":
    risk_manager = RiskManager(risk_percent=1.0)

    guardian_approved = {
        "approved": True,
        "final_decision": "BUY",
        "reason": "Operación aprobada por Guardian",
        "confidence": 100,
    }

    approval = risk_manager.approve_trade(guardian_approved)

    position = risk_manager.calculate_position_size(
        account_balance=10000,
        stop_distance_pips=20,
        pip_value_per_unit=0.0001,
    )

    print("APROBACIÓN")
    print(approval)

    print()

    print("CÁLCULO DE RIESGO")
    print(position)