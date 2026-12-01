# week03/client.py
import time
import httpx

BASE = "http://127.0.0.1:8000"


class TokenProvider:
    def __init__(self, client_id: str, client_secret: str):
        self.client_id, self.client_secret = client_id, client_secret
        self._token, self._expires_at = None, 0.0

    def get(self) -> str:
        if self._token and time.time() < self._expires_at - 60:   # 60s safety margin
            return self._token
        r = httpx.post(f"{BASE}/token", data={"grant_type": "client_credentials",
                       "client_id": self.client_id, "client_secret": self.client_secret})
        r.raise_for_status()
        data = r.json()
        self._token, self._expires_at = data["access_token"], time.time() + data["expires_in"]
        print("fetched new token")
        return self._token


def call(tp: TokenProvider, method: str, path: str, **kw) -> httpx.Response:
    return httpx.request(method, BASE + path,
                         headers={"Authorization": f"Bearer {tp.get()}"}, **kw)


if __name__ == "__main__":
    bot = TokenProvider("support-bot", "s3cret")
    print(call(bot, "GET", "/tickets").status_code)
    print(call(bot, "GET", "/tickets?status=open").status_code)
    reporter = TokenProvider("reporting", "r3port")
    print("reporting read:", call(reporter, "GET", "/tickets").status_code)
    r = call(reporter, "POST", "/tickets", json={"title": "x", "customer_id": 1})
    print("reporting write:", r.status_code, r.json())
    bad = httpx.get(BASE + "/tickets", headers={"Authorization": "Bearer not-a-token"})
    print("garbage token:", bad.status_code)

# run (server running in another tab): uv run python -m week03.client
