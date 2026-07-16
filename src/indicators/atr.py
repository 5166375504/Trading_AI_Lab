import pandas as pd


class ATRIndicator:
    def __init__(self, period=14):
        self.period = period

    def calculate(self, data):
        high_low = data["high"] - data["low"]
        high_close = (data["high"] - data["close"].shift()).abs()
        low_close = (data["low"] - data["close"].shift()).abs()

        true_range = pd.concat(
            [high_low, high_close, low_close],
            axis=1
        ).max(axis=1)

        atr = true_range.rolling(window=self.period).mean()

        return atr


if __name__ == "__main__":
    df = pd.DataFrame({
        "high":  [101,102,103,104,103,102,105,106,108,109,111,110,112,113,115],
        "low":   [99,100,101,102,101,100,103,104,106,107,109,108,110,111,113],
        "close": [100,101,102,103,102,101,104,105,107,108,110,109,111,112,114]
    })

    atr = ATRIndicator()

    print(atr.calculate(df))