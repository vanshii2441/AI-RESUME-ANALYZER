# AI Resume Analyzer

A Streamlit resume analyzer that extracts text from an uploaded PDF and uses the Google Gemini API to provide ATS-style feedback, skill detection, and role recommendations.

## Local setup

1. Install Python 3.11 or 3.12.
2. Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

4. Configure the Gemini API key:

```powershell
setx GENAI_API_KEY "YOUR_API_KEY"
```

5. Run the app:

```powershell
streamlit run app.py
```

Then open `http://localhost:8501`.

## Deploy to Streamlit Cloud

1. Push this repository to GitHub.
2. Open Streamlit Cloud and create a new app from the repo.
3. In the Streamlit Cloud app settings, add a secret named `GENAI_API_KEY` with your Gemini API key.
4. Deploy the app. Streamlit Cloud will install dependencies from `requirements.txt` automatically.

## Local Streamlit secrets (optional)

If you want to use local Streamlit secrets during development, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and replace `YOUR_API_KEY` with your real key.

## Deploy to Heroku / Railway

1. Push this repository to GitHub.
2. Add `Procfile` and `requirements.txt`.
3. Set the environment variable `GENAI_API_KEY` in the deployment dashboard.
4. Deploy the app.

## Notes

- Do not store API keys directly in `app.py` or commit them to version control.
- The app reads the API key from `GENAI_API_KEY`.
