from openai import OpenAI
import os
from dotenv import load_dotenv

# load the .env file so OPENAI_API_KEY is set in the environment
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

models = client.models.list()
for m in models.data:
    # some Model objects may not expose permission, so handle safely
    perms = None
    if hasattr(m, "permission"):
        perms = [p.get("type") for p in m.permission]
    print(m.id, "-", perms)
    if perms is None:
        print("full model data:", m)
