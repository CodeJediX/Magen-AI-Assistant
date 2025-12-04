import asyncio
import edge_tts
import pygame
import os

# "Jane" is a great choice!
VOICE = "en-US-JaneNeural"

async def _generate_audio(text):
    # I added 'rate="+20%"' here to make her speak faster
    communicate = edge_tts.Communicate(text, VOICE, rate="+20%")
    await communicate.save("voice.mp3")

def speak(text):
    print(f"Magen: {text}")
    
    # 1. Download
    try:
        asyncio.run(_generate_audio(text))
    except Exception as e:
        print("Error: No internet connection.")
        return

    # 2. Play
    try:
        pygame.mixer.init()
        pygame.mixer.music.load("voice.mp3")
        pygame.mixer.music.play()
        
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            
    except Exception as e:
        print(f"Audio Error: {e}")
    finally:
        pygame.mixer.quit()
        if os.path.exists("voice.mp3"):
            try:
                os.remove("voice.mp3")
            except:
                pass

if __name__ == "__main__":
    speak("Hello! I am speaking 20 percent faster now. This should feel much snappier!")