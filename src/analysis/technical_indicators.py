from __future__ import annotations

import pandas as pd


class TechnicalIndicators:
    """
    Calcula indicadores tecnicos usando velas reales normalizadas.

    SOLO ANALISIS.
    No toma decisiones.
    No ejecuta operaciones.
    """

    @staticmethod
    def calculate(candles: list[dict]) -> dict:

        if len(candles) < 100:
            raise ValueError(
                "Se necesitan al menos 100 velas para el analisis."
            )

        df = pd.DataFrame(candles)

        required = {"open", "high", "low", "close"}

        if not required.issubset(df.columns):
            raise ValueError(
                "Faltan campos OHLC requeridos."
            )

        close = df["close"].astype(float)
        high = df["high"].astype(float)
        low = df["low"].astype(float)

        # EMA
        ema20 = close.ewm(
            span=20,
            adjust=False,
        ).mean()

        ema50 = close.ewm(
            span=50,
            adjust=False,
        ).mean()

        # RSI 14
        delta = close.diff()

        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)

        avg_gain = gain.ewm(
            alpha=1 / 14,
            adjust=False,
            min_periods=14,
        ).mean()

        avg_loss = loss.ewm(
            alpha=1 / 14,
            adjust=False,
            min_periods=14,
        ).mean()

        rs = avg_gain / avg_loss.replace(
            0,
            float("nan"),
        )

        rsi = 100 - (
            100 / (1 + rs)
        )

        # ATR
        previous_close = close.shift(1)

        true_range = pd.concat(
            [
                high - low,
                (high - previous_close).abs(),
                (low - previous_close).abs(),
            ],
            axis=1,
        ).max(axis=1)

        atr = true_range.ewm(
            alpha=1 / 14,
            adjust=False,
            min_periods=14,
        ).mean()

        # Promedio reciente del ATR
        atr_average = atr.rolling(
            window=20,
            min_periods=20,
        ).mean()

        # Directional Movement
        up_move = high.diff()
        down_move = -low.diff()

        plus_dm = up_move.where(
            (up_move > down_move)
            & (up_move > 0),
            0.0,
        )

        minus_dm = down_move.where(
            (down_move > up_move)
            & (down_move > 0),
            0.0,
        )

        smoothed_plus_dm = plus_dm.ewm(
            alpha=1 / 14,
            adjust=False,
            min_periods=14,
        ).mean()

        smoothed_minus_dm = minus_dm.ewm(
            alpha=1 / 14,
            adjust=False,
            min_periods=14,
        ).mean()

        plus_di = 100 * (
            smoothed_plus_dm / atr
        )

        minus_di = 100 * (
            smoothed_minus_dm / atr
        )

        di_sum = plus_di + minus_di

        dx = 100 * (
            (plus_di - minus_di).abs()
            / di_sum.replace(
                0,
                float("nan"),
            )
        )

        adx = dx.ewm(
            alpha=1 / 14,
            adjust=False,
            min_periods=14,
        ).mean()

        values = {
            "price": float(close.iloc[-1]),
            "ema20": float(ema20.iloc[-1]),
            "ema50": float(ema50.iloc[-1]),
            "rsi14": float(rsi.iloc[-1]),
            "atr14": float(atr.iloc[-1]),
            "atr_average": float(
                atr_average.iloc[-1]
            ),
            "adx14": float(adx.iloc[-1]),
            "plus_di14": float(
                plus_di.iloc[-1]
            ),
            "minus_di14": float(
                minus_di.iloc[-1]
            ),
        }

        for name, value in values.items():
            if pd.isna(value):
                raise ValueError(
                    f"Indicador invalido: {name}"
                )

        return {
            "price": round(
                values["price"],
                5,
            ),
            "ema20": round(
                values["ema20"],
                5,
            ),
            "ema50": round(
                values["ema50"],
                5,
            ),
            "rsi14": round(
                values["rsi14"],
                2,
            ),
            "atr14": round(
                values["atr14"],
                6,
            ),
            "atr_average": round(
                values["atr_average"],
                6,
            ),
            "adx14": round(
                values["adx14"],
                2,
            ),
            "plus_di14": round(
                values["plus_di14"],
                2,
            ),
            "minus_di14": round(
                values["minus_di14"],
                2,
            ),
            "candles_used": len(df),
        }