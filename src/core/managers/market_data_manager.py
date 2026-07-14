from config.settings import APP_NAME


class MarketDataManager:

    def __init__(self):
        self.provider = "Simulado"

    def connect(self):
        print(f"Conectando a datos de mercado ({self.provider})...")

    def get_data(self):
        print("Obteniendo datos del mercado...")


if __name__ == "__main__":
    market = MarketDataManager()
    market.connect()
    market.get_data()