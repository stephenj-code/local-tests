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
