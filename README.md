# GAI-026 – Onboarding Guide Assistant

A beginner-friendly Streamlit prototype that creates role-specific onboarding checklists from a fictional local company policy.

## Important
This starter version uses a deterministic local mock generator. It does **not** connect to a live generative-AI model or an external company system.

## 🚀 live app link 
https://gai-026-app-guide-assistant-ayxrros6vbdan25wztck5o.streamlit.app/
## Run on Windows
1. Install Python.
2. Open this folder in VS Code.
3. Open Terminal > New Terminal.
4. Run: `python -m pip install -r requirements.txt`
5. Run: `python -m streamlit run app.py`
6. To test: `python -m pytest -v`

## Files
- `app.py` – Streamlit user interface
- `onboarding.py` – checklist generation logic
- `policy.json` – fictional sample company policy
- `prompt_template.txt` – intended AI instruction template
- `test_onboarding.py` – automated tests
- `requirements.txt` – Python dependencies
