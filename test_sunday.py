import os
from dotenv import load_dotenv
from google import genai

# 1. Load the vault
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

print("--- Sunday System Check (Google GenAI) ---")

if not api_key:
    print("❌ Error: GEMINI_API_KEY not found in .env file.")
else:
    print(f"✅ Key found! (Starts with: {api_key[:8]}...)")

    try:
        # create a central client object; env var is automatically used if not passed
        client = genai.Client(api_key=api_key)

        # optional: show a few available models so we know what's valid
        print("🔗 Querying available Gemini models...")
        pager = client.models.list()
        # pager yields Model objects directly; collect their names
        names = [m.name for m in pager]
        print(f"🧠 {len(names)} models available. sample:", names[:5])

        if names:
            chosen = names[0]
        else:
            chosen = "gemini-1.5"        # simple generate call with the first model
        print(f"\n✉️  Using model {chosen} to send a test prompt...")
        resp = client.models.generate_content(
            model=chosen,
            contents="Sunday, this is Bel. Are you there?"
        )
        print("\n--- Response Received ---")
        print(f"🤖 Sunday says: {resp.text}")
        print("\n✅ SUCCESS! Sunday is alive with the new GenAI SDK.")

    except Exception as e:
        print(f"\n❌ Connection failed: {e}")