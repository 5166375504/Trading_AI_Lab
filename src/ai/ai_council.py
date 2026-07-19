from __future__ import annotations

import json
from dataclasses import dataclass

from src.ai.gemini_client import GeminiClient
from src.ai.claude_client import ClaudeClient


@dataclass
class CouncilResult:
    engine_decision: str
    gemini: dict
    claude: dict
    final_status: str


class AICouncil:
    """
    Consejo IA de Trading AI Lab.

    Arquitectura:
    1. El motor matematico propone BUY / SELL / NO TRADE.
    2. Gemini analiza la propuesta.
    3. Claude audita.
    4. El Consejo decide si puede avanzar a Guardian.

    Ninguna IA ejecuta operaciones.

    Regla fail-closed:
    error, contradiccion, duda o formato invalido = BLOQUEADO.
    """

    VALID_ENGINE_DECISIONS = {
        "BUY",
        "SELL",
        "NO TRADE",
    }

    AI_DIRECTION_MAP = {
        "BUY": "COMPRAR",
        "SELL": "VENDER",
    }

    def __init__(self) -> None:
        self.gemini = GeminiClient()
        self.claude = ClaudeClient()

    @staticmethod
    def _parse_json(raw: str) -> dict:
        raw = raw.strip()

        if raw.startswith("```"):
            raw = raw.replace("```json", "")
            raw = raw.replace("```", "")
            raw = raw.strip()

        data = json.loads(raw)

        if not isinstance(data, dict):
            raise ValueError(
                "La respuesta IA no es un objeto JSON valido."
            )

        return data

    def evaluate(
        self,
        market_context: str,
        engine_decision: str,
    ) -> CouncilResult:

        engine_decision = str(
            engine_decision
        ).upper().strip()

        # 1. Validar decision del motor
        if engine_decision not in self.VALID_ENGINE_DECISIONS:
            return CouncilResult(
                engine_decision=engine_decision,
                gemini={"status": "NO_EJECUTADO"},
                claude={"status": "NO_EJECUTADO"},
                final_status="BLOQUEADO",
            )

        # 2. NO TRADE no necesita gastar llamadas IA
        if engine_decision == "NO TRADE":
            return CouncilResult(
                engine_decision=engine_decision,
                gemini={
                    "status": "NO_EJECUTADO",
                    "reason": "Motor determino NO TRADE",
                },
                claude={
                    "status": "NO_EJECUTADO",
                    "reason": "No existe operacion para auditar",
                },
                final_status="SIN_OPERACION",
            )

        expected_ai_direction = self.AI_DIRECTION_MAP[
            engine_decision
        ]

        gemini_context = f"""
PROPUESTA DEL MOTOR MATEMATICO:
{engine_decision}

CONTEXTO DEL MERCADO:
{market_context}

Analiza si la propuesta del motor esta fundamentada.

No inventes una operacion diferente solo para generar actividad.
Si la informacion no es suficiente, responde ESPERAR.
"""

        # 3. Gemini analiza
        try:
            gemini_raw = self.gemini.analyze(
                gemini_context
            )
            gemini = self._parse_json(
                gemini_raw
            )
        except Exception as exc:
            return CouncilResult(
                engine_decision=engine_decision,
                gemini={"error": str(exc)},
                claude={"status": "NO_EJECUTADO"},
                final_status="BLOQUEADO",
            )

        gemini_decision = str(
            gemini.get("decision", "")
        ).upper().strip()

        if gemini_decision not in {
            "COMPRAR",
            "VENDER",
            "ESPERAR",
        }:
            return CouncilResult(
                engine_decision=engine_decision,
                gemini=gemini,
                claude={"status": "NO_EJECUTADO"},
                final_status="BLOQUEADO",
            )

        # 4. Si Gemini recomienda esperar, no hay operacion
        if gemini_decision == "ESPERAR":
            return CouncilResult(
                engine_decision=engine_decision,
                gemini=gemini,
                claude={
                    "status": "NO_EJECUTADO",
                    "reason": "Gemini recomienda esperar",
                },
                final_status="SIN_OPERACION",
            )

        # 5. Gemini debe coincidir con direccion del motor
        if gemini_decision != expected_ai_direction:
            return CouncilResult(
                engine_decision=engine_decision,
                gemini=gemini,
                claude={
                    "status": "NO_EJECUTADO",
                    "reason": (
                        "Direccion de Gemini contradice "
                        "al motor matematico"
                    ),
                },
                final_status="BLOQUEADO",
            )

        # 6. Claude audita la propuesta completa
        audit_context = f"""
DECISION DEL MOTOR:
{engine_decision}

CONTEXTO ORIGINAL:
{market_context}

ANALISIS DE GEMINI:
{json.dumps(gemini, ensure_ascii=False)}

Audita esta propuesta.

Prioridad absoluta:
preservacion del capital.

Una aprobacion NO significa ejecutar.
Solo significa que puede avanzar hacia Guardian.
"""

        try:
            claude_raw = self.claude.analyze(
                audit_context
            )
            claude = self._parse_json(
                claude_raw
            )
        except Exception as exc:
            return CouncilResult(
                engine_decision=engine_decision,
                gemini=gemini,
                claude={"error": str(exc)},
                final_status="BLOQUEADO",
            )

        veredicto = str(
            claude.get("veredicto", "")
        ).upper().strip()

        riesgo = str(
            claude.get("riesgo", "")
        ).upper().strip()

        # 7. Validacion estricta
        if veredicto not in {
            "APROBAR",
            "RECHAZAR",
            "REVISAR",
        }:
            final_status = "BLOQUEADO"

        elif riesgo not in {
            "BAJO",
            "MEDIO",
            "ALTO",
        }:
            final_status = "BLOQUEADO"

        elif veredicto == "RECHAZAR":
            final_status = "BLOQUEADO"

        elif riesgo == "ALTO":
            final_status = "BLOQUEADO"

        elif veredicto == "REVISAR":
            final_status = "REVISION_MANUAL"

        elif (
            veredicto == "APROBAR"
            and riesgo in {"BAJO", "MEDIO"}
        ):
            final_status = (
                "CANDIDATO_PARA_GUARDIAN"
            )

        else:
            final_status = "BLOQUEADO"

        return CouncilResult(
            engine_decision=engine_decision,
            gemini=gemini,
            claude=claude,
            final_status=final_status,
        )