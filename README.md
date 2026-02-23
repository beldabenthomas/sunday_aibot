# AI Chat Bot (Sunday)

This repository contains a simple AI chat bot built with `customtkinter` and the Google Gemini API. It is designed as a personal productivity assistant.

## Getting Started

1. **Create a GitHub repository** on your account (e.g. `sunday-ai-chatbot`).
2. **Clone the repo** locally or initialize git in this folder:
   ```bash
   cd c:\Users\belda\sunday
   git init
   ```
3. **Set up remote** (replace your URL):
   ```bash
   git remote add origin https://github.com/<your-username>/<repo-name>.git
   ```
4. **Environment variables**
   - Rename `.env.example` to `.env` and add your Gemini API key:
     ```env
     GEMINI_API_KEY=sk-...
     ```
   - The actual `.env` file is ignored by `.gitignore` so your key won’t be pushed.
5. **Install dependencies** (make sure your virtualenv is activated):
   ```powershell
   pip install -r requirements.txt
   ```
   *(create a `requirements.txt` if you don’t already have one, e.g., `customtkinter`, `python-dotenv`, `google-genai`).*

6. **Commit and push**
   ```bash
   git add .
   git commit -m "Initial commit: AI chat bot without memory"
   git push -u origin main
   ```

## Notes

- The repository includes a `.env.example` file with the variable name; always keep your real API key private.
- If you accidentally commit an API key, remove it and rotate the key immediately.

---

This project currently does _not_ store any conversation history (memory version not included). Enjoy building!
