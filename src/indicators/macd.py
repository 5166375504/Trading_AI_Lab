import pandas as pd


class MACDIndicator:

    def __init__(self, fast=12, slow=26, signal=9):
        self.fast = fast
        self.slow = slow
        self.signal = signal

    def calculate(self, data):

        ema_fast = data["close"].ewm(span=self.fast, adjust=False).mean()
        ema_slow = data["close"].ewm(span=self.slow, adjust=False).mean()

        macd = ema_fast - ema_slow
        signal = macd.ewm(span=self.signal, adjust=False).mean()
        histogram = macd - signal

        return pd.DataFrame({
            "MACD": macd,
            "Signal": signal,
            "Histogram": histogram
        })


if __name__ == "__main__":

    df = pd.DataFrame({
        "close": [100,101,102,103,102,101,104,105,107,108,110,109,108,111,112,114]
    })

    macd = MACDIndicator()

    print(macd.calculate(df))