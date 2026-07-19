from src.core.oanda_market_feed import OandaMarketFeed
from src.analysis.technical_indicators import TechnicalIndicators


print("=" * 60)
print("TRADING AI LAB - PRUEBA DE MERCADO REAL")
print("MODO: SOLO LECTURA / SIN EJECUCION")
print("=" * 60)

feed = OandaMarketFeed()

candles = feed.get_latest_candles(
    instrument="EUR_USD",
    granularity="M15",
    count=200,
)

print()
print("VELAS RECIBIDAS:", len(candles))

indicators = TechnicalIndicators.calculate(candles)

print()
print("INDICADORES TECNICOS")
print("-" * 60)

for key, value in indicators.items():
    print(f"{key}: {value}")

print()
print("RESULTADO: DATOS OANDA PROCESADOS CORRECTAMENTE")
print("ORDENES EJECUTADAS: 0")