# week03/auth.py
import os
import time
import jwt
from fastapi import Depends, Form, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

SECRET = os.getenv("JWT_SECRET", "dev-secret-change-me")
CLIENTS = {
    "support-bot": {"secret": "s3cret", "scopes": ["tickets:read", "tickets:write"]},
    "reporting":   {"secret": "r3port", "scopes": ["tickets:read"]},
}


def issue_token(grant_type: str = Form(), client_id: str = Form(),
                client_secret: str = Form()):
    if grant_type != "client_credentials":
        raise HTTPException(400, "unsupported_grant_type")
    client = CLIENTS.get(client_id)
    if not client or client["secret"] != client_secret:
        raise HTTPException(401, "invalid_client")
    now = int(time.time())
    claims = {"sub": client_id, "scope": " ".join(client["scopes"]), "iat": now, "exp": now + 3600}
    return {"access_token": jwt.encode(claims, SECRET, algorithm="HS256"),
            "token_type": "bearer", "expires_in": 3600}


bearer = HTTPBearer()


def require_scope(scope: str):
    def check(creds: HTTPAuthorizationCredentials = Depends(bearer)) -> dict:
        try:
            claims = jwt.decode(creds.credentials, SECRET, algorithms=["HS256"],
                                options={"require": ["exp", "scope"]})
        except jwt.ExpiredSignatureError:
            raise HTTPException(401, "token expired")
        except jwt.InvalidTokenError:
            raise HTTPException(401, "invalid token")
        if scope not in claims["scope"].split():
            raise HTTPException(403, f"missing scope {scope}")
        return claims
    return check
