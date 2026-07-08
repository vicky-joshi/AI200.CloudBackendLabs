import logging
import os

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_required_config(name: str) -> str:
    value = os.getenv(name)

    if value is None:
        raise ValueError(f"Missing required environment variable: {name}")
    return value


try:
    cosmos_endpoint = get_required_config("COSMOS_DB_ENDPOINT")
    logger.info("Cosmos endpoint loaded: %s", cosmos_endpoint)
except ValueError as e:
    logger.error("Error: %s", e)
finally:
    logger.info("Finished attempting to retrieve configuration.")
