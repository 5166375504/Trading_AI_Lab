from __future__ import annotations

import os

import anthropic
from dotenv import load_dotenv


class ClaudeClient:
    """
    Claude dentro de Trading AI Lab.

    Rol:
    - Auditor crítico del análisis.
    - Detecta riesgos e inconsistencias.
    - Prioriza preservación de capital.
    - No ejecuta operaciones.
    - No tiene acceso directo a OANDA.
    """

    def __init__(self, model: str = "claude-sonnet-4-5") -> None:
        load_dotenv()

        if not os.getenv("ANTHROPIC_API_KEY"):
            raise RuntimeError(
                "ANTHROPIC_API_KEY no está configurada."
            )

        self.model = model
        self.client = anthropic.Anthropic()

    def analyze(self, context: str) -> str:
        prompt = f"""
Eres Claude, auditor crítico de Trading AI Lab.

Debes revisar la información recibida buscando:
- Riesgos.
- Errores de lógica.
- Contradicciones.
- Información insuficiente.
- Razones para NO arriesgar capital.

IMPORTANTE:
Tu VEREDICTO evalúa si la DECISIÓN propuesta es prudente.
Por ejemplo, puedes APROBAR una decisión de ESPERAR.

No puedes ejecutar operaciones.
No puedes enviar órdenes a OANDA.

CONTEXTO A AUDITAR:

{context}

Responde SOLO con JSON válido.
No uses markdown.
No escribas texto fuera del JSON.

Formato obligatorio:

{{
  "veredicto": "APROBAR|RECHAZAR|REVISAR",
  "riesgo": "BAJO|MEDIO|ALTO",
  "razon": "explicacion breve"
}}
"""

        response = self.client.messages.create(
            model=self.model,
            max_tokens=300,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )

        if not response.content:
            raise RuntimeError(
                "Claude devolvió una respuesta vacía."
            )

        return response.content[0].text.strip()


if __name__ == "__main__":
    claude = ClaudeClient()

    result = claude.analyze(
        """
        PRUEBA INTERNA.
        DECISION PROPUESTA: ESPERAR.
        No existen datos suficientes para operar.
        """
    )

    print(result)