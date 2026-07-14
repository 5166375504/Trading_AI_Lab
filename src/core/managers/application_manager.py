from config.settings import APP_NAME
from src.core.engine.trading_engine import TradingEngine


class ApplicationManager:
    def __init__(self):
        self.engine = TradingEngine()

    def start(self):
        print(f"Iniciando {APP_NAME}...")
        self.engine.start()
        print("Aplicación lista.")


if __name__ == "__main__":
    app = ApplicationManager()
    app.start()