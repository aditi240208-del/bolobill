# BoloBill
A voice-first bill understanding prototype that helps users hear a simple explanation of a sample grocery bill in a chosen language.

## Features
- Sample grocery receipt with items, quantities, prices, and total
- English, Telugu, Kannada, Hindi, and Tamil language options
- Local explanation strings and browser speech playback
- Responsive screen
- Starts without API keys or a `.env` file

This prototype does not yet scan real receipts or verify merchant bills.

## Run locally
Python 3.10+ recommended.
```bash
python -m venv .venv
pip install -r requirements.txt
python app.py
```
Open http://localhost:5000

## Run with Docker
```bash
docker compose up --build
```
Open http://localhost:5000

## Voice note
Speech uses the browser's SpeechSynthesis API. Available voices depend on the browser and device. If a language voice is missing, speech may not sound correct.

## Routes
- `GET /` — main application
- `GET /api/bill` — sample bill
- `POST /api/explanation` — language-specific explanation
- `GET /health` — health check

## Future development
Receipt upload, OCR, additional languages, AI-assisted explanation with fallback, and user testing.
