import pandas as pd


class ADXIndicator:
    def __init__(self, period=14):
        if period <= 0:
            raise ValueError("El período debe ser mayor que cero.")

        self.period = period

    def calculate(self, data):
        required_columns = {"high", "low", "close"}

        if not required_columns.issubset(data.columns):
            raise ValueError(
                "Los datos deben contener las columnas: high, low y close."
            )

        high = data["high"]
        low = data["low"]
        close = data["close"]

        previous_close = close.shift(1)

        true_range = pd.concat(
            [
                high - low,
                (high - previous_close).abs(),
                (low - previous_close).abs(),
            ],
            axis=1,
        ).max(axis=1)

        upward_move = high.diff()
        downward_move = -low.diff()

        plus_dm = upward_move.where(
            (upward_move > downward_move) & (upward_move > 0),
            0.0,
        )

        minus_dm = downward_move.where(
            (downward_move > upward_move) & (downward_move > 0),
            0.0,
        )

        atr = true_range.rolling(window=self.period).mean()

        plus_di = (
            100
            * plus_dm.rolling(window=self.period).mean()
            / atr
        )

        minus_di = (
            100
            * minus_dm.rolling(window=self.period).mean()
            / atr
        )

        denominator = plus_di + minus_di

        dx = (
            100
            * (plus_di - minus_di).abs()
            / denominator.replace(0, pd.NA)
        )

        adx = dx.rolling(window=self.period).mean()

        return pd.DataFrame(
            {
                "ADX": adx,
                "+DI": plus_di,
                "-DI": minus_di,
            }
        )


if __name__ == "__main__":
    df = pd.DataFrame(
        {
            "high": [
                101, 102, 103, 104, 105, 106, 107, 108, 109, 110,
                111, 112, 113, 114, 115, 116, 117, 118, 119, 120,
                121, 122, 123, 124, 125, 126, 127, 128, 129, 130,
                131, 132, 133, 134, 135, 136, 137, 138, 139, 140,
            ],
            "low": [
                99, 100, 101, 102, 103, 104, 105, 106, 107, 108,
                109, 110, 111, 112, 113, 114, 115, 116, 117, 118,
                119, 120, 121, 122, 123, 124, 125, 126, 127, 128,
                129, 130, 131, 132, 133, 134, 135, 136, 137, 138,
            ],
            "close": [
                100, 101, 102, 103, 104, 105, 106, 107, 108, 109,
                110, 111, 112, 113, 114, 115, 116, 117, 118, 119,
                120, 121, 122, 123, 124, 125, 126, 127, 128, 129,
                130, 131, 132, 133, 134, 135, 136, 137, 138, 139,
            ],
        }
    )

    indicator = ADXIndicator(period=14)
    print(indicator.calculate(df).tail(10))