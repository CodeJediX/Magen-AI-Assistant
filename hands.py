import os
import webbrowser
import time

def open_app(app_name):
    app_name = app_name.lower()
    
    if "notepad" in app_name:
        print("Hands: Opening Notepad...")
        os.system("start notepad")
        return True
    
    elif "calculator" in app_name:
        print("Hands: Opening Calculator...")
        os.system("start calc")
        return True
        
    elif "chrome" in app_name or "browser" in app_name:
        print("Hands: Opening Chrome...")
        os.system("start chrome")
        return True
    
    return False

def search_google(query):
    print(f"Hands: Searching Google for '{query}'...")
    # This opens your default browser to the search page
    webbrowser.open(f"https://www.google.com/search?q={query}")

def play_music_on_youtube(song_name):
    print(f"Hands: Playing {song_name} on YouTube...")
    webbrowser.open(f"https://www.youtube.com/results?search_query={song_name}")

def system_control(command):
    if "shutdown" in command:
        print("Hands: I am shutting down the computer in 10 seconds...")
        # WARNING: This actually turns off your PC.
        # Remove the '#' below to make it real:
        # os.system("shutdown /s /t 10") 
        
    elif "restart" in command:
        print("Hands: Restarting...")
        # os.system("shutdown /r /t 10")

# Test it!
if __name__ == "__main__":
    print("Testing Magen's Hands...")
    
    # 1. Test Notepad
    open_app("notepad")
    time.sleep(2) # Wait 2 seconds
    
    # 2. Test Google Search
    search_google("How to build an AI")