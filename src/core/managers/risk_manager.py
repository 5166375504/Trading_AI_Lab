class RiskManager:

    def __init__(self):
        self.max_risk = 2

    def check_risk(self):
        print(f"Riesgo máximo por operación: {self.max_risk}%")

    def approve_trade(self):
        print("Operación aprobada.")


if __name__ == "__main__":
    risk = RiskManager()
    risk.check_risk()
    risk.approve_trade()