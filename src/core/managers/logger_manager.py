from loguru import logger
from pathlib import Path

# Crear la carpeta logs si no existe
Path("logs").mkdir(exist_ok=True)

# Configurar el archivo de log
logger.add(
    "logs/trading_ai.log",
    rotation="10 MB",
    retention="7 days",
    level="INFO",
)


class LoggerManager:
    def info(self, message):
        logger.info(message)

    def warning(self, message):
        logger.warning(message)

    def error(self, message):
        logger.error(message)


if __name__ == "__main__":
    log = LoggerManager()

    log.info("Trading AI Lab iniciado")
    log.warning("Mensaje de prueba")
    log.error("Error de prueba")