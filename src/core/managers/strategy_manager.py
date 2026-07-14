class StrategyManager:

    def __init__(self):
        self.strategy = "EMA Cross"

    def load_strategy(self):
        print(f"Estrategia cargada: {self.strategy}")

    def run_strategy(self):
        print("Buscando oportunidades de trading...")


if __name__ == "__main__":
    strategy = StrategyManager()
    strategy.load_strategy()
    strategy.run_strategy()