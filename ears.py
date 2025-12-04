import speech_recognition as sr

def listen():
    # 1. Setup the Microphone
    r = sr.Recognizer()
    
    with sr.Microphone() as source:
        print("Magen is listening... (Speak now!)")
        
        # 2. Filter out background noise
        r.adjust_for_ambient_noise(source)
        
        # 3. Listen to the audio
        audio = r.listen(source)

    try:
        # 4. Turn audio into text (Using Google's free server)
        print("Magen is thinking...")
        text = r.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "I could not understand what you said."
    except sr.RequestError:
        return "I have no internet connection for my ears."

# Test it!
if __name__ == "__main__":
    while True:
        result = listen()
        print(f"You said: {result}")
        if result.lower() == "exit":
            break