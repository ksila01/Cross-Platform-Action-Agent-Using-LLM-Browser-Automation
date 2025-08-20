# Cross-Platform Action Agent (LLM + Browser Automation)

This prototype automates **sending an email** across two different web UIs: **Gmail Web** and **Outlook Web**,
via Playwright. It accepts a natural-language command, parses it, plans UI steps, and executes them with
provider-specific adapters.

## Features
- Natural-language command → normalized `EmailTask`
- Provider adapters: Gmail, Outlook
- Playwright automation with resilient selectors and retries
- CLI and FastAPI endpoint
- JSON step logging + screenshots on failure

## Quick Start

> Python 3.10+ recommended

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install  # install browsers
```

### Authenticate (mock/real)
1. Create (or use) a dedicated test account for each provider.
2. Run the helper to capture a logged-in storage state:
   ```bash
   python -m agent.auth_capture --provider=gmail --out auth_gmail.json
   python -m agent.auth_capture --provider=outlook --out auth_outlook.json
   ```
   This opens a visible browser window. Log in manually; upon success, the storage state is saved.

### Send an email (CLI)
```bash
# Gmail
python -m agent.cli "send email to joe@example.com saying 'Hello from my automation system'" --provider=gmail --auth auth_gmail.json

# Outlook
python -m agent.cli "email alice@example.com Subject: Update Body: The build is green" --provider=outlook --auth auth_outlook.json
```

### Run the API
```bash
uvicorn agent.api:app --reload
# POST JSON: {"command":"send email to joe@example.com 'hey there'","provider":"gmail","auth":"auth_gmail.json"}
```

## Notes
- Use **demo accounts only**. Do not store real credentials.
- Logs are written under `runs/<timestamp>/...`.
- Selectors may drift; adapters include primary + fallback locators and retries.
- This repo is a starting point; refine selectors and recovery as needed.
