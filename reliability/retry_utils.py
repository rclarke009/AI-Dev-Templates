from tenacity import (
    retry, stop_after_attempt, wait_exponential, 
    retry_if_exception_type, before_sleep_log
)
import logging
from openai import (
    RateLimitError, APIConnectionError, APITimeoutError, 
    APIError, BadRequestError, AuthenticationError
)
# Add more providers as needed (Anthropic, etc.)

logger = logging.getLogger(__name__)

# === Retry Strategy for LLM / External API Calls ===
llm_retry = retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=1.5, min=1, max=60),
    retry=retry_if_exception_type((
        RateLimitError,
        APIConnectionError,
        APITimeoutError,
        APIError,           # catches most 5xx
        ConnectionError,
        TimeoutError,
        OSError,
    )),
    reraise=True,
    before_sleep=before_sleep_log(logger, logging.WARNING),
)

# === Use it like this ===
@llm_retry
async def call_llm_api(prompt: str, **kwargs):
    """Example decorated function"""
    ...