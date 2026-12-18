# Sabino Financial Education Automation

Portfolio project for financial literacy and multichannel automation using Python, Gemini, n8n, Telegram, Gmail, FastAPI and Streamlit.

[Portuguese documentation and original screenshots](README.md)

The screenshots document the original MVP. Independent integration acceptance is pending. Educational use only; no personalized investment recommendations. Use synthetic data and local credentials.

## Local API
Install requirements in a virtual environment and run:
```bash
python -m uvicorn api.main:app --host 127.0.0.1 --port 8000
```
Open http://127.0.0.1:8000/docs. The agent requires its own configuration and data dependencies.
