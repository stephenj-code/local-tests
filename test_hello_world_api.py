import os

import httpx
from dotenv import load_dotenv

load_dotenv()

KEYCLOAK_URL = "https://keycloak.project-solomon.ai"
REALM        = "solomon"
CLIENT_ID     = "hello-world-api-sa"   # service account client
CLIENT_SECRET = os.environ["CLIENT_SECRET"]  # from the sealed secret, set in .env
API_BASE      = "https://hello-world-api.project-solomon.ai"


def get_token() -> str:
    resp = httpx.post(
        f"{KEYCLOAK_URL}/realms/{REALM}/protocol/openid-connect/token",
        data={
            "grant_type":    "client_credentials",
            "client_id":     "hello-world-api",
            "client_secret": CLIENT_SECRET,
            "audience":      "hello-world-api",   # Istio JWT policy checks this
        },
    )
    resp.raise_for_status()
    return resp.json()["access_token"]


def main():
    token = get_token()
    print("token is:", token)
    headers = {"Authorization": f"Bearer {token}"}

    health = httpx.get(f"{API_BASE}/health", headers=headers)
    print("health:", health.json())

    ready = httpx.get(f"{API_BASE}/ready", headers=headers)
    print("ready: ", ready.json())


if __name__ == "__main__":
    main()
