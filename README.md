# Clinic Booking Assistant

A bilingual Arabic/English, document-grounded clinic assistant built with FastAPI and a browser chat UI.

## Features

- Gemini and OpenAI-compatible chat-completions providers
- API keys entered only in the browser session; no `.env` key is required
- Citation-backed answers from clinic documents
- Explicit no-answer behavior for unsupported questions
- SQLite appointment booking with conflict prevention
- Input and slot validation
- Demo booking UI; no real patient data

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

Open http://127.0.0.1:8000.

API docs: http://127.0.0.1:8000/docs.

## Test real AI

1. Start the app.
2. Choose Gemini or OpenAI.
3. Enter your own key in the password field and select **Connect**.
4. Ask: `What are the clinic hours?`
5. Ask: `ما هي تكلفة الاستشارة؟`
6. Ask an unsupported question such as `Does the clinic offer MRI?`

The browser clears the key input and keeps the key only in JavaScript memory for the page session. It is sent as an HTTP request header and is never written to `.env`, SQLite, or the repository. Reloading or closing the page discards it.

## Test

```powershell
python -m pytest -q
```

## Docker

```powershell
docker compose up --build
```

The container does not require an API key. Use the browser to provide a key at test time.

## Security and scope

This is a fictional educational prototype, not a medical or production system. It does not provide diagnosis or prescribe treatment. Do not enter real patient information. API keys should be restricted in the provider dashboard and rotated if exposed.
