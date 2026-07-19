from __future__ import annotations

import os

from dotenv import load_dotenv
from google import genai


class GeminiClient:
    """
    Cliente de Gemini para Trading AI Lab.

    Rol:
    - Analista macro y de contexto.
    - Solo analiza y recomienda.
    - No ejecuta órdenes.
    - No tiene acceso directo a OANDA.
    """

    def __init__(self, model: str = "gemini-flash-latest") -> None:
        load_dotenv()

        if not os.getenv("GEMINI_API_KEY"):
            raise RuntimeError("GEMINI_API_KEY no está configurada.")

        self.model = model
        self.client = genai.Client()

    def analyze(self, market_context: str) -> str:
        prompt = f"""
Eres Gemini dentro del proyecto Trading AI Lab.

Tu función es analizar contexto de mercado con prioridad absoluta
en preservación de capital.

No puedes ejecutar operaciones.
No puedes enviar órdenes a OANDA.

Contexto:

{market_context}

Responde SOLO con JSON válido.
No uses markdown.
No escribas texto fuera del JSON.

Formato obligatorio:

{{
  "decision": "COMPRAR|VENDER|ESPERAR",
  "confianza": 0,
  "razon": "explicacion breve"
}}
"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
        )

        if not response.text:
            raise RuntimeError("Gemini devolvió una respuesta vacía.")

        return response.text.strip()


if __name__ == "__main__":
    gemini = GeminiClient()

    result = gemini.analyze(
        "Prueba interna. No existen datos suficientes para operar."
    )

    print(result)