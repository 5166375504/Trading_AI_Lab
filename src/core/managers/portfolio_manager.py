class PortfolioManager:

    def __init__(self):
        self.balance = 10000

    def show_balance(self):
        print(f"Balance actual: ${self.balance}")

    def update_balance(self, profit):
        self.balance += profit
        print(f"Nuevo balance: ${self.balance}")


if __name__ == "__main__":
    portfolio = PortfolioManager()
    portfolio.show_balance()
    portfolio.update_balance(250)