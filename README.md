# Swertres Results Messenger Bot (Python / Flask)

This repository contains a minimal Facebook Messenger webhook scaffold written in Python (Flask).

What I added
- app.py: Flask webhook server with GET /webhook (verification) and POST /webhook (message handling).
- requirements.txt: Python dependencies.
- .env.example: example environment variables.
- Procfile: for Heroku-style deployments.
- .gitignore

Quick start (local)
1. Create a Facebook App and a Page, then obtain a Page Access Token. In the App -> Webhooks, you'll set the webhook URL later (after running ngrok).
2. Set environment variables (see .env.example):
   - PAGE_ACCESS_TOKEN
   - VERIFY_TOKEN (a random string you choose)
   - FB_API_VERSION (optional, default v17.0)
3. Install deps and run locally:

   python -m venv .venv
   source .venv/bin/activate  # or .\.venv\Scripts\activate on Windows
   pip install -r requirements.txt
   python app.py

4. Expose your local server with ngrok and register the webhook URL in your Facebook App:

   ngrok http 5000

   If ngrok gives you https://abcd.ngrok.io, set the webhook callback URL to:
   https://abcd.ngrok.io/webhook

   In the subscription fields select: messages and messaging_postbacks

5. Use the Page Access Token to send messages from your Page and test the bot.

Notes / next steps
- The repository contains a placeholder response for the 'results' command. Tell me how you want to fetch the swertres results (from a website, an API, or a file) and I can wire that up.
- Do NOT commit your tokens/secrets. Use environment variables or your host's secret store.
- Optional: add signature verification (using APP_SECRET) for extra security. See Facebook docs for X-Hub-Signature verification.

Deployment suggestions
- Render, Heroku, Railway, or similar services work well. Ensure the app is reachable over HTTPS and update the webhook URL in the Facebook App settings.

