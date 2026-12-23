# ⚡ Agentic Check

Paste buggy Python code, describe what it should do, and an AI model rewrites it.

**Live demo:** https://agentic-check-39kq3tpzd2y7ahceueyvli.streamlit.app/

Built with Streamlit and the Groq API (`openai/gpt-oss-20b`).

## Run locally

1. `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and add your Groq API key
3. `streamlit run app.py`

Review the generated code before using it: it is not run or tested automatically.
