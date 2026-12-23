# Python environment setup

Run from the repo root (`local-tests`).

## PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install httpx python-dotenv
python test_hello_world_api.py
```

If activation is blocked by the execution policy, run this once, then activate again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

## Git Bash

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install httpx python-dotenv
python test_hello_world_api.py
```

## Secrets

Put the real value in `.env` (it is gitignored):

```
CLIENT_SECRET=<your-client-secret>
```

## Leaving the environment

```
deactivate
```

## Common HTTP status codes

The first digit gives the class: `2xx` success, `3xx` redirect, `4xx` problem with the
request, `5xx` problem on the server side.

| Code | Name | Meaning |
|------|------|---------|
| 200 | OK | The request succeeded |
| 201 | Created | A new resource was created |
| 202 | Accepted | The request was accepted and will be processed later |
| 204 | No Content | Succeeded, with no response body |
| 301 | Moved Permanently | The resource has a new permanent URL |
| 302 | Found | Temporary redirect, often to a login page |
| 304 | Not Modified | The cached copy is still current |
| 307 | Temporary Redirect | Temporary redirect that keeps the method and body |
| 308 | Permanent Redirect | Permanent redirect that keeps the method and body |
| 400 | Bad Request | The request is malformed |
| 401 | Unauthorized | Credentials are missing or invalid |
| 403 | Forbidden | The server refuses to allow this request |
| 404 | Not Found | No resource at this URL |
| 405 | Method Not Allowed | The URL exists but does not accept this method |
| 408 | Request Timeout | The server gave up waiting for the request |
| 409 | Conflict | The request clashes with the current state of the resource |
| 415 | Unsupported Media Type | The body's content type is not accepted |
| 422 | Unprocessable Content | The body is well formed but fails validation |
| 429 | Too Many Requests | Rate limit reached |
| 500 | Internal Server Error | The server hit an unexpected error |
| 502 | Bad Gateway | A proxy got an invalid response from the server behind it |
| 503 | Service Unavailable | The service cannot handle requests right now |
| 504 | Gateway Timeout | A proxy timed out waiting for the server behind it |
