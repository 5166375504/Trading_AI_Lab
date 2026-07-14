class BrokerManager:

    def __init__(self):
        self.broker = "Simulado"

    def connect(self):
        print(f"Conectando al broker {self.broker}...")

    def disconnect(self):
        print("Broker desconectado.")


if __name__ == "__main__":
    broker = BrokerManager()
    broker.connect()
    broker.disconnect()