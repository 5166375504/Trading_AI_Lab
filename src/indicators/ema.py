import pandas as pd


class EMAIndicator:
    def __init__(self, period=20):
        self.period = period

    def calculate(self, data):
        return data["close"].ewm(span=self.period, adjust=False).mean()


if __name__ == "__main__":
    df = pd.DataFrame({
        "close": [100, 101, 102, 103, 102, 101, 104, 105, 106]
    })

    ema = EMAIndicator(period=5)
    print(ema.calculate(df))