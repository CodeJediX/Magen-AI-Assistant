from flask import Flask, render_template, jsonify, Response
import threading
import time
import webbrowser
import psutil
import os
import brain
import ears
import mouth
import hands
import eyes 
import memory
import home 

app = Flask(__name__)

# GLOBAL VARIABLES
current_status = "STANDBY"
current_message = "Waiting for input..."

def gen_frames():
    """Video streaming generator function."""
    while True:
        frame_data = eyes.cam.get_frame_bytes()
        if frame_data:
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_data + b'\r\n')
        time.sleep(0.05) 

# --- MAGEN'S MAIN INTELLIGENCE LOOP ---
def run_magen_logic():
    global current_status, current_message
    
    mouth.speak("Magen System Online. Listening for commands.")
    time.sleep(1)

    while True:
        current_status = "LISTENING..."
        user_text = ears.listen()

        # Handle silent/network errors gracefully
        if "could not understand" in user_text: continue
        if "no internet" in user_text:
            current_message = "Error: No Internet"
            continue

        current_message = f"You: {user_text}"
        current_status = "PROCESSING..."

        command_executed = False
        txt = user_text.lower()
        
        # --- 1. VOLUME CONTROL COMMANDS ---
        if "volume" in txt or "sound" in txt or "mute" in txt:
            # We pass the full text so it can detect "low", "full", "50", etc.
            result = home.control_device("volume", txt)
            mouth.speak(result)
            command_executed = True

        # --- 2. HOME / DEVICE COMMANDS ---
        elif "turn on" in txt or "switch on" in txt or "enable" in txt:
            if "light" in txt:
                home.control_device("light", "ON")
                mouth.speak("Maximizing screen brightness.")
                command_executed = True
            elif "keyboard" in txt or "keys" in txt:
                home.control_device("keyboard", "ON")
                mouth.speak("Toggling keyboard lights.")
                command_executed = True
            elif "bluetooth" in txt:
                home.control_device("bluetooth", "ON")
                mouth.speak("Opening Bluetooth settings.")
                command_executed = True
            elif "wifi" in txt:
                home.control_device("wifi", "ON")
                mouth.speak("Opening WiFi settings.")
                command_executed = True
            elif "night light" in txt or "night mode" in txt:
                home.control_device("night", "ON")
                mouth.speak("Opening Night Light settings.")
                command_executed = True

        elif "turn off" in txt or "switch off" in txt or "disable" in txt:
            if "light" in txt:
                home.control_device("light", "OFF")
                mouth.speak("Dimming screen.")
                command_executed = True
            elif "keyboard" in txt or "keys" in txt:
                home.control_device("keyboard", "OFF")
                mouth.speak("Toggling keyboard lights.")
                command_executed = True
            elif "bluetooth" in txt:
                home.control_device("bluetooth", "OFF")
                mouth.speak("Opening Bluetooth settings.")
                command_executed = True

        # --- 3. MEMORY COMMAND ---
        elif "remember that" in txt:
            fact = txt.replace("remember that", "").strip()
            memory.save_memory("User Fact", fact)
            mouth.speak("Saved to long-term memory.")
            command_executed = True

        # --- 4. VISION COMMAND ---
        elif "look" in txt or "see" in txt or "what is this" in txt:
            mouth.speak("Capturing visual.")
            current_status = "ANALYZING..."
            image_path = eyes.cam.capture_file("capture.jpg")
            if image_path:
                reply = brain.look_and_think("Describe this briefly.", image_path)
                current_message = f"Magen: {reply}"
                mouth.speak(reply)
                command_executed = True
            else:
                mouth.speak("Camera error.")

        # --- 5. SYSTEM COMMANDS ---
        elif "open" in txt:
            if hands.open_app(txt):
                mouth.speak("Opening.")
                command_executed = True
        elif "search" in txt:
            q = txt.replace("search", "").strip()
            mouth.speak(f"Searching for {q}")
            hands.search_google(q)
            command_executed = True
        elif "play" in txt:
            s = txt.replace("play", "").strip()
            mouth.speak(f"Playing {s}")
            hands.play_music_on_youtube(s)
            command_executed = True
        elif "exit" in txt or "shutdown system" in txt:
             mouth.speak("Shutting down system. Goodbye.")
             os._exit(0)

        # --- 6. GENERAL CONVERSATION ---
        if not command_executed:
            current_status = "THINKING..."
            reply = brain.think(user_text)
            current_message = f"Magen: {reply}"
            mouth.speak(reply)
            
        time.sleep(1)
        current_status = "STANDBY"

# --- FLASK ROUTES ---
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/get_update')
def get_update():
    # Hardware Stats
    cpu = psutil.cpu_percent(interval=None)
    ram = psutil.virtual_memory().percent
    try: batt = psutil.sensors_battery().percent
    except: batt = 100 
    
    # Home Stats
    home_status = home.get_home_status()
    
    return jsonify({
        'status': current_status, 
        'message': current_message, 
        'cpu': cpu, 'ram': ram, 'batt': batt,
        'home': home_status
    })

if __name__ == "__main__":
    t = threading.Thread(target=run_magen_logic, daemon=True)
    t.start()
    
    print("Launching Interface...")
    webbrowser.open('http://127.0.0.1:5000')
    app.run(debug=False, port=5000)