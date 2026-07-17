# Deployment Guide

## Streamlit Community Cloud (recommended, free)

1. Push this repo to GitHub (public)
2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app**
3. Select the repo, branch `main`, main file `app.py`
4. Under **Advanced settings → Secrets**, add (if using OpenAI):
   ```toml
   OPENAI_API_KEY = "sk-..."
   AI_PROVIDER = "openai"
   ```
   (Ollama won't be reachable from Streamlit Cloud since it's a hosted local server — use OpenAI or disable AI explanations in the deployed demo.)
5. Deploy. You'll get a URL like `https://your-app.streamlit.app`

## Render

1. New **Web Service** → connect your GitHub repo
2. Build command: `pip install -r requirements.txt`
3. Start command:
   ```
   streamlit run app.py --server.port $PORT --server.address 0.0.0.0
   ```
4. Add environment variables (`AI_PROVIDER`, `OPENAI_API_KEY`, etc.) under **Environment**
5. Deploy

## Railway

1. New Project → **Deploy from GitHub repo**
2. Railway auto-detects Python; add a **Start Command**:
   ```
   streamlit run app.py --server.port $PORT --server.address 0.0.0.0
   ```
3. Add environment variables under **Variables**
4. Deploy — Railway assigns a public URL automatically

## GitHub Pages (documentation only)

GitHub Pages serves static content only — it cannot run the Streamlit app itself. Use it to host project documentation (e.g. a rendered version of this README) and link to your live Streamlit Cloud / Render demo for the actual app.

1. Settings → Pages → source: `main` branch, `/docs` folder (create a `docs/index.md` if you want a docs site)
2. Or simpler: skip Pages and just link the live demo URL in the README badges section

## Notes on AI Provider Choice for Public Demos

If deploying publicly with AI explanations enabled, use OpenAI with a **rate-limited or capped API key** to avoid unexpected costs from public traffic, or leave `enable_ai` off by default and let visitors opt in.
