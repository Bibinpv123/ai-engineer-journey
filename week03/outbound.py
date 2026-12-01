# week03/outbound.py
import logging
import httpx
from tenacity import (before_sleep_log, retry, retry_if_exception,
                      stop_after_attempt, wait_exponential)

log = logging.getLogger("support")
logging.basicConfig(level=logging.INFO)


def is_retryable(exc: BaseException) -> bool:
    if isinstance(exc, httpx.TransportError):            # timeouts, connection refused
        return True
    if isinstance(exc, httpx.HTTPStatusError):
        return exc.response.status_code >= 500           # never retry 4xx
    return False


@retry(retry=retry_if_exception(is_retryable), stop=stop_after_attempt(3),
       wait=wait_exponential(min=1, max=8), reraise=True,
       before_sleep=before_sleep_log(log, logging.WARNING))
def notify_crm(url: str, payload: dict) -> dict:
    r = httpx.post(url, json=payload, timeout=5)
    r.raise_for_status()
    return r.json()


if __name__ == "__main__":
    try:
        notify_crm("http://127.0.0.1:9/hook", {"case_id": 42})
    except httpx.ConnectError:
        print("gave up after 3 attempts")

# run: uv run python -m week03.outbound
