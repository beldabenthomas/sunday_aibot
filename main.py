import customtkinter as ctk
from openai import OpenAI
import os
from dotenv import load_dotenv
import json

# 1. Load Security & API
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 2. GUI Settings
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class ProductivityApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Bel's AI Coach")
        self.geometry("500x650")

        # Chat History Display
        self.chat_display = ctk.CTkTextbox(self, width=460, height=500, corner_radius=10)
        self.chat_display.pack(pady=20, padx=20)
        self.chat_display.insert("0.0", "Coach: Hello Bel! What's the main goal we're crushing today?\n\n")

        # Input Area
        self.input_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.input_frame.pack(fill="x", padx=20)

        self.entry = ctk.CTkEntry(self.input_frame, placeholder_text="Tell me your goal...", width=350)
        self.entry.pack(side="left", padx=(0, 10))
        self.entry.bind("<Return>", lambda event: self.send_message())

        self.send_btn = ctk.CTkButton(self.input_frame, text="Send", command=self.send_message, width=80)
        self.send_btn.pack(side="left")

    def send_message(self):
        user_text = self.entry.get()
        if not user_text: return

        # Show user message
        self.chat_display.insert("end", f"Bel: {user_text}\n\n")
        self.entry.delete(0, "end")

        # AI LOGIC
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are Bel's personal Productivity Coach. Your job is to break down goals into tiny steps and stop them from doom-scrolling. Be encouraging but firm."},
                    {"role": "user", "content": user_text}
                ]
            )
            ai_reply = response.choices[0].message.content
            self.chat_display.insert("end", f"Coach: {ai_reply}\n\n")
            self.chat_display.see("end") # Auto-scroll to bottom
        except Exception as e:
            self.chat_display.insert("end", f"Error: {str(e)}\n\n")

if __name__ == "__main__":
    app = ProductivityApp()
    app.mainloop()