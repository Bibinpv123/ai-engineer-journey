# week03/send_webhook.py
import hashlib, hmac, json, sys
import httpx

secret = (sys.argv[1] if len(sys.argv) > 1 else "whsec-dev").encode()
body = json.dumps({"event": "case.updated", "case_id": 42}).encode()
sig = hmac.new(secret, body, hashlib.sha256).hexdigest()
r = httpx.post("http://127.0.0.1:8000/webhooks/crm", content=body,
               headers={"x-signature": sig, "content-type": "application/json"})
print(r.status_code, r.json())

# run: uv run python -m week03.send_webhook
#      uv run python -m week03.send_webhook wrong-secret
