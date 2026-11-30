# week1/fetch_profile.py
import json
import os
from pathlib import Path

import httpx
from dotenv import load_dotenv


def fetch_profile(user: str) -> dict | None:
    try:
        resp = httpx.get(f"https://api.github.com/users/{user}", timeout=10)
        resp.raise_for_status()
        return resp.json()
    except httpx.TimeoutException:
        print("The request timed out. Try again.")
    except httpx.HTTPStatusError as e:
        print(f"GitHub returned {e.response.status_code} for user '{user}'.")
    except httpx.RequestError as e:
        print(f"Network problem: {e}")
    return None


if __name__ == "__main__":
    load_dotenv()
    key = os.getenv("DEMO_API_KEY")
    print(f"Key loaded: {key[:6]}...")   # never print a full key

    profile = fetch_profile(os.getenv("GITHUB_USER", "octocat"))
    if profile:
        keep = {k: profile[k] for k in ["login", "name", "public_repos", "followers", "created_at"]}
        Path("data").mkdir(exist_ok=True)
        Path("data/profile.json").write_text(json.dumps(keep, indent=2))
        print("Saved data/profile.json")

# run:
# uv run python week1/fetch_profile.py
