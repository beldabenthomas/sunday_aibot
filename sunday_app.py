import customtkinter as ctk
from google import genai
import os
from dotenv import load_dotenv

# 1. Setup Sunday's Brain
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# pick a default model; you can override with MODEL_NAME env var
MODEL_NAME = os.getenv("MODEL_NAME", "models/gemini-2.5-flash")

# dump available models for debugging (prints to console)
def list_models():
    try:
        models = client.models.list()
        print("Available models:")
        for m in models:
            # models objects expose `name` not `id`
            print("  ", m.name)
    except Exception as err:
        print("Unable to list models:", err)

list_models()

# 2. Configure the Window Look
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SundayApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Sunday: Bel's Personal Assistant")
        self.geometry("500x700")

        # Chat Area (Where Sunday speaks)
        self.chat_display = ctk.CTkTextbox(self, width=460, height=550, corner_radius=15)
        self.chat_display.pack(pady=20, padx=20)
        self.chat_display.insert("0.0", "Sunday: Welcome back, Bel. I'm ready to focus. What's our main goal?\n\n")

        # Input Frame
        self.input_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.input_frame.pack(fill="x", padx=20, pady=(0, 20))

        self.entry = ctk.CTkEntry(self.input_frame, placeholder_text="Talk to Sunday...", width=340, height=40)
        self.entry.pack(side="left", padx=(0, 10))
        self.entry.bind("<Return>", lambda event: self.send_to_sunday())

        self.send_btn = ctk.CTkButton(self.input_frame, text="Send", width=80, height=40, command=self.send_to_sunday)
        self.send_btn.pack(side="left")

    def send_to_sunday(self):
        user_input = self.entry.get()
        if not user_input.strip(): return

        # Show Bel's message
        self.chat_display.insert("end", f"Bel: {user_input}\n\n")
        self.entry.delete(0, "end")

        try:
            # call with configured model name
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=f"You are Sunday, Bel's productivity assistant. Reply to: {user_input}"
            )
            
            self.chat_display.insert("end", f"Sunday: {response.text}\n\n")
            self.chat_display.see("end")
        except Exception as e:
            # if 404 Not Found, suggest checking model name
            err_str = str(e)
            if "NOT_FOUND" in err_str or "404" in err_str:
                err_str += (
                    "\nCheck that MODEL_NAME or hardcoded value is valid "
                    "(`client.models.list()` shows available models)."
                )
            self.chat_display.insert("end", f"Sunday: Error - {err_str}\n\n")

if __name__ == "__main__":
    app = SundayApp()
    app.mainloop()