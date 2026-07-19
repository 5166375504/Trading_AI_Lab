from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

import requests


class AnalysisReporter:
    """
    Registra análisis del laboratorio y opcionalmente
    los envía a n8n.

    NO ejecuta órdenes.
    """

    def __init__(
        self,
        webhook_url: str,
        log_file: str = "logs/analysis_log.jsonl",
    ) -> None:
        self.webhook_url = webhook_url
        self.log_path = Path(log_file)

        self.log_path.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

    def save_local(self, payload: dict) -> None:
        record = {
            "timestamp_utc": datetime.now(
                timezone.utc
            ).isoformat(),
            **payload,
        }

        with self.log_path.open(
            "a",
            encoding="utf-8",
        ) as file:
            file.write(
                json.dumps(
                    record,
                    ensure_ascii=False,
                )
                + "\n"
            )

    def send_to_n8n(
        self,
        payload: dict,
        timeout: int = 15,
    ) -> dict:
        response = requests.post(
            self.webhook_url,
            json=payload,
            timeout=timeout,
        )

        response.raise_for_status()

        return {
            "status_code": response.status_code,
            "ok": True,
        }

    def report(self, payload: dict) -> dict:
        self.save_local(payload)

        try:
            n8n_result = self.send_to_n8n(
                payload
            )

        except Exception as exc:
            n8n_result = {
                "ok": False,
                "error": str(exc),
            }

        return {
            "saved_local": True,
            "n8n": n8n_result,
        }