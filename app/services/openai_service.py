from openai import OpenAI, APIStatusError, APITimeoutError
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)


class AIServiceUnavailableError(Exception):

    pass


client = OpenAI(
    api_key=settings.openai_api_key,
    timeout=settings.openai_timeout,
    max_retries=settings.openai_max_retries,
)


def generate_response(message: str) -> str:
    try:
        response = client.responses.create(model="gpt-5.4-mini", input=message)

        return response.output_text

    except APITimeoutError as exc:

        logger.exception("OpenAI request timed out")

        raise AIServiceUnavailableError() from exc

    except APIStatusError as exc:

        logger.exception("OpenAI API returned status %s", exc.status_code)
        if exc.status_code >= 500:

            raise AIServiceUnavailableError() from exc

        raise

    except Exception:

        logger.exception("OpenAI request failed")

        raise
