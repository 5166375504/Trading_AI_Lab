class PerformanceManager:

    def __init__(self):
        self.trades = 25
        self.win_rate = 72.5

    def show_statistics(self):
        print(f"Operaciones realizadas: {self.trades}")
        print(f"Win Rate: {self.win_rate}%")


if __name__ == "__main__":
    performance = PerformanceManager()
    performance.show_statistics()