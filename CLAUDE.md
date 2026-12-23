# local-tests

Black-box tests, run from a laptop, for applications deployed on the Solomon cluster.
The tests call each app's public URL. They do not build or deploy anything.

**This repo is public. `solomon` and the app repos are private.** Never copy IPs, node
names, manifests, internal architecture or secret values from them into this repo.

## Where things live

| What | Where |
|------|-------|
| Platform repo (manifests, templates, provisioning) | `~/solomon` |
| App source and endpoints | `stephenj-code/<app>` on GitHub (read with `gh api`) |
| Apps that are deployed | `~/solomon/argocd-apps/` (also holds platform components) |

`git -C ~/solomon pull` before relying on it. To learn what an app exposes, read its
`app.yaml` and `app/routes.py` (path differs for non-Python templates). Do not guess
endpoints or response shapes.

## Running

Setup is in `SETUP.md`.

```bash
.venv/Scripts/python test_hello_world_api.py
```

## How auth works

- URL: `https://<subdomain>.project-solomon.ai` (`subdomain` in the app's `app.yaml`)
- Token: POST to
  `https://keycloak.project-solomon.ai/realms/solomon/protocol/openid-connect/token`
  with `grant_type=client_credentials`
- `client_id` is the app name, with no `-sa` suffix. The token's audience must match the app.
- Send `Authorization: Bearer <token>` on every request, including `/health` and `/ready`.

This applies to `api`, `agent`, `rust` and `go` apps. `react` and `ui: true` apps use
browser SSO, so test them in a browser. `react` apps have no service account.
`job` and `cronjob` apps have no HTTP endpoint to call.

## Secrets

- Secrets go in `.env` (gitignored). Read them with `os.environ`, never hardcode them.
- One secret per app. `hello-world-api` uses `CLIENT_SECRET`; name new ones
  `<APP_NAME>_CLIENT_SECRET` (for example `SMOKE_TEST_CLIENT_SECRET`).
- Never print, log or commit a secret or token. Do not display `.env`.
- The value is the `KEYCLOAK_CLIENT_SECRET` key of the `keycloak-client` secret in the
  app's namespace:

```bash
kubectl get secret keycloak-client -n <namespace> \
  -o jsonpath='{.data.KEYCLOAK_CLIENT_SECRET}' | base64 -d
```

Redirect it into `.env` without showing it on screen.

## Writing a test

- One file per app: `test_<app_name>.py`, following `test_hello_world_api.py`.
- Assert on status code and body. Printing a response is not a test.
- Set a timeout on every request.
- Cover `/health`, `/ready`, each route in the app, and a request with no token (expect 403).
- Tests hit the live deployment. Ask before adding one that creates, changes or deletes data.

## Reading failures

| Symptom | Likely cause |
|---------|--------------|
| 401 from Keycloak token endpoint | Wrong `client_id` or secret in `.env` |
| 401 from the app | Token invalid, expired or wrong audience |
| 403 from the app | No token, or an Istio policy denies the request |
| 404 | Route not registered, or wrong hostname |
| 503 on `/ready` | App cannot reach its database |

## Boundaries

- From this repo, treat the cluster as read-only: `kubectl get`, `describe` and `logs`.
- Fixes to an app belong in its repo, and platform or Keycloak fixes in `~/solomon`.
  Describe the problem and ask before editing either.
