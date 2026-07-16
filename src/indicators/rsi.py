import pandas as pd


class RSIIndicator:

    def __init__(self, period=14):
        self.period = period

    def calculate(self, data):
        delta = data["close"].diff()

        gain = delta.where(delta > 0, 0)
        loss = -delta.where(delta < 0, 0)

        avg_gain = gain.rolling(self.period).mean()
        avg_loss = loss.rolling(self.period).mean()

        rs = avg_gain / avg_loss

        rsi = 100 - (100 / (1 + rs))

        return rsi


if __name__ == "__main__":

    df = pd.DataFrame({
        "close": [100,101,102,103,102,101,104,105,107,108,110,109,108,111,112,114]
    })

    rsi = RSIIndicator()

    print(rsi.calculate(df))