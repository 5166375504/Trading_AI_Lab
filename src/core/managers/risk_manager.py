class RiskManager:
    """
    Gestion deterministica de riesgo de Trading AI Lab.

    Politica:
    - Riesgo permitido por operacion: 0.25% a 0.50%.
    - Nunca aumenta riesgo despues de perdidas.
    - Solo calcula posicion si Guardian aprobo.
    - No ejecuta ordenes.
    """

    MIN_RISK_PERCENT = 0.25
    MAX_RISK_PERCENT = 0.50

    def __init__(self, risk_percent=0.50):
        if not (
            self.MIN_RISK_PERCENT
            <= risk_percent
            <= self.MAX_RISK_PERCENT
        ):
            raise ValueError(
                "El riesgo por operacion debe estar "
                "entre 0.25% y 0.50%."
            )

        self.risk_percent = risk_percent

    def calculate_risk_amount(self, account_balance):
        if account_balance <= 0:
            raise ValueError(
                "El balance debe ser mayor que cero."
            )

        return account_balance * (
            self.risk_percent / 100
        )

    def approve_trade(self, guardian_result):
        if not isinstance(guardian_result, dict):
            return {
                "approved": False,
                "reason": "Resultado de Guardian invalido",
            }

        if guardian_result.get("approved") is not True:
            return {
                "approved": False,
                "reason": guardian_result.get(
                    "reason",
                    "Guardian no autorizo la operacion",
                ),
            }

        if (
            guardian_result.get("next_stage")
            != "RISK_MANAGER"
        ):
            return {
                "approved": False,
                "reason": (
                    "Flujo de autorizacion invalido"
                ),
            }

        return {
            "approved": True,
            "reason": (
                "Guardian valido. "
                "Autorizado solo para calcular riesgo."
            ),
        }

    def calculate_position_size(
        self,
        account_balance,
        stop_distance_pips,
        pip_value_per_unit,
    ):
        if account_balance <= 0:
            raise ValueError(
                "El balance debe ser mayor que cero."
            )

        if stop_distance_pips <= 0:
            raise ValueError(
                "La distancia del stop debe ser "
                "mayor que cero."
            )

        if pip_value_per_unit <= 0:
            raise ValueError(
                "El valor del pip debe ser mayor que cero."
            )

        risk_amount = self.calculate_risk_amount(
            account_balance
        )

        position_units = risk_amount / (
            stop_distance_pips
            * pip_value_per_unit
        )

        return {
            "account_balance": account_balance,
            "risk_percent": self.risk_percent,
            "risk_amount": round(
                risk_amount,
                2,
            ),
            "stop_distance_pips": (
                stop_distance_pips
            ),
            "position_units": round(
                position_units
            ),
        }


if __name__ == "__main__":
    risk_manager = RiskManager(
        risk_percent=0.50
    )

    guardian_result = {
        "approved": True,
        "final_decision": "BUY",
        "reason": (
            "Guardian autoriza evaluacion de riesgo"
        ),
        "confidence": 90,
        "next_stage": "RISK_MANAGER",
    }

    print(
        risk_manager.approve_trade(
            guardian_result
        )
    )

    print(
        risk_manager.calculate_position_size(
            account_balance=10000,
            stop_distance_pips=20,
            pip_value_per_unit=0.0001,
        )
    )