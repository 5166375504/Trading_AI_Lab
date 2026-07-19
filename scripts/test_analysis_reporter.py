import os

from dotenv import load_dotenv

from src.core.analysis_reporter import AnalysisReporter


load_dotenv()

webhook = os.getenv(
    "N8N_ANALYSIS_WEBHOOK"
)

if not webhook:
    raise RuntimeError(
        "Falta N8N_ANALYSIS_WEBHOOK en .env"
    )

reporter = AnalysisReporter(
    webhook_url=webhook
)

payload = {
    "tipo": "LAB_TEST",
    "instrument": "EUR_USD",
    "decision": "NO TRADE",
    "confidence": 40,
    "reason": "Prueba de integración n8n",
    "orders_sent": 0,
}

result = reporter.report(payload)

print(result)