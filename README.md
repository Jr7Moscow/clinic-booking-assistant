# Clinic Booking Assistant

A bilingual Arabic/English, document-grounded clinic assistant built with FastAPI and a browser chat UI.

## Features

- Gemini and OpenAI-compatible chat-completions providers
- Optional API-key authentication through the `X-Provider-Key` request header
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

## Live testing

Open the public test link, try the chat and booking forms, and optionally expand **AI test connection** to enter a temporary Gemini or OpenAI key. The key is retained only in browser memory for the page session.

API testing is also available through http://127.0.0.1:8000/docs.

Example chat request:

```json
{
  "question": "What are the clinic hours?",
  "provider": "gemini"
}
```

Provide a Gemini or OpenAI key only through the `X-Provider-Key` header when calling the API. Without a key, the service explicitly reports that AI is not connected. Keys are not stored in `.env`, SQLite, or the repository.

## Test

```powershell
python -m pytest -q
```

## Docker

```powershell
docker compose up --build
```

The container runs the document and booking features without an API key. Add a key through the API header only when testing generated AI answers.

## Security and scope

This is a fictional educational prototype, not a medical or production system. It does not provide diagnosis or prescribe treatment. Do not enter real patient information. API keys should be restricted in the provider dashboard and rotated if exposed.
