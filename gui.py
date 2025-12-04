import customtkinter as ctk
import threading
import time
import brain
import ears
import mouth
import hands

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class MagenApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Window setup
        self.title("Magen AI Assistant")
        self.geometry("500x650")
        self.grid_columnconfigure(0, weight=1)

        # Title
        self.label = ctk.CTkLabel(self, text="MAGEN", font=("Roboto", 24, "bold"))
        self.label.grid(row=0, column=0, pady=20)

        # Chat Area
        self.chat_display = ctk.CTkTextbox(self, width=450, height=400, font=("Arial", 14))
        self.chat_display.grid(row=1, column=0, padx=20, pady=10)
        self.chat_display.insert("0.0", "Magen: System Online. Click START to chat freely.\n\n")
        self.chat_display.configure(state="disabled")

        # Status Label
        self.status_label = ctk.CTkLabel(self, text="Ready", text_color="gray")
        self.status_label.grid(row=2, column=0, pady=5)

        # START / STOP Button
        self.is_listening = False
        self.button = ctk.CTkButton(self, text="START CONVERSATION", height=50, fg_color="green", hover_color="darkgreen", command=self.toggle_listening)
        self.button.grid(row=3, column=0, pady=20)

    def log_message(self, speaker, message):
        self.chat_display.configure(state="normal")
        self.chat_display.insert("end", f"{speaker}: {message}\n\n")
        self.chat_display.configure(state="disabled")
        self.chat_display.see("end")

    def toggle_listening(self):
        if not self.is_listening:
            # Turn ON
            self.is_listening = True
            self.button.configure(text="STOP CONVERSATION", fg_color="red", hover_color="darkred")
            self.status_label.configure(text="Auto-Listening Mode ON", text_color="#00FF00")
            threading.Thread(target=self.run_loop, daemon=True).start()
        else:
            # Turn OFF
            self.is_listening = False
            self.button.configure(text="START CONVERSATION", fg_color="green", hover_color="darkgreen")
            self.status_label.configure(text="Stopping...", text_color="yellow")

    def run_loop(self):
        while self.is_listening:
            # 1. Update Status
            self.status_label.configure(text="Listening...", text_color="#00FF00")
            
            # 2. Listen
            user_text = ears.listen()

            # If stopped while listening, break the loop
            if not self.is_listening:
                break

            # Error handling (Don't speak errors, just ignore/log)
            if "could not understand" in user_text:
                continue # Listen again silently
            if "no internet" in user_text:
                self.log_message("System", "No Internet")
                break

            self.log_message("You", user_text)
            self.status_label.configure(text="Thinking...", text_color="cyan")

            # 3. Check Commands
            command_executed = False
            
            if "open" in user_text.lower():
                if hands.open_app(user_text):
                    mouth.speak("Opening application.")
                    command_executed = True
            
            elif "search" in user_text.lower():
                q = user_text.lower().replace("search", "").strip()
                mouth.speak(f"Searching for {q}")
                hands.search_google(q)
                command_executed = True

            elif "play" in user_text.lower():
                s = user_text.lower().replace("play", "").strip()
                mouth.speak(f"Playing {s}")
                hands.play_music_on_youtube(s)
                command_executed = True
                
            elif "exit" in user_text.lower():
                mouth.speak("Goodbye.")
                self.toggle_listening() # Turn off switch
                break

            # 4. Brain (Gemini)
            if not command_executed:
                reply = brain.think(user_text)
                self.log_message("Magen", reply)
                mouth.speak(reply)

            # 5. Brief Pause (So she doesn't hear herself)
            time.sleep(1) 

        # Loop Finished
        self.status_label.configure(text="Ready", text_color="gray")

if __name__ == "__main__":
    app = MagenApp()
    app.mainloop()