import brain
import ears
import mouth
import hands

def run_magen():
    mouth.speak("System Online. I am listening.")

    while True:
        # 1. Listen
        user_text = ears.listen().lower() # Convert to lowercase for easier matching
        
        # Error handling (skip loop if she didn't hear)
        if "could not understand" in user_text or "no internet" in user_text:
            print(f"Log: {user_text}") 
            continue

        print(f"You said: {user_text}")

        # --- COMMAND CENTER (HANDS) ---
        
        # Command 1: EXIT
        if "exit" in user_text or "goodbye" in user_text:
            mouth.speak("Goodbye! Shutting down.")
            break

        # Command 2: OPEN APPS
        # We check if the hands can handle this request
        if "open" in user_text:
            if hands.open_app(user_text):
                mouth.speak("Opening application.")
                continue # Skip the brain, go back to listening

        # Command 3: GOOGLE SEARCH
        if "search" in user_text or "google" in user_text:
            query = user_text.replace("search", "").replace("google", "").replace("for", "").strip()
            mouth.speak(f"Searching for {query}")
            hands.search_google(query)
            continue

        # Command 4: YOUTUBE MUSIC
        if "play" in user_text:
            song = user_text.replace("play", "").strip()
            mouth.speak(f"Playing {song} on YouTube")
            hands.play_music_on_youtube(song)
            continue

        # --- CHAT MODE (BRAIN) ---
        
        # If no commands were found, ask the Brain (Gemini)
        reply = brain.think(user_text)
        mouth.speak(reply)

if __name__ == "__main__":
    run_magen()