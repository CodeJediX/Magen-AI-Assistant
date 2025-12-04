import screen_brightness_control as sbc
import pyautogui
import os
import time
import pythoncom # Required for Volume control in threads
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# --- CONFIGURATION ---
# On HP Victus, if 'Action Keys' are ON in BIOS, 'f4' toggles light.
# If OFF, you might need to try 'fn' + 'f4' manually, but Python sends 'f4'.
KEYBOARD_LIGHT_KEY = 'f4' 

# Database of device states (for the UI)
devices = {
    "light": "OFF",    
    "keyboard": "OFF", 
    "wifi": "ON",      
    "bluetooth": "ON"
}

# --- 1. VOLUME CONTROL ENGINE ---
def set_volume(level_text):
    try:
        # Initialize COM library for this thread (Fixes "CoInitialize" errors)
        pythoncom.CoInitialize()
        
        # Connect to Windows Audio System
        audio_devices = AudioUtilities.GetSpeakers()
        interface = audio_devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = interface.QueryInterface(IAudioEndpointVolume)
        
        # Determine target volume (0.0 to 1.0)
        target_vol = 0.5 # Default Medium
        text_response = ""
        
        level_text = level_text.lower()

        if "full" in level_text or "max" in level_text or "high" in level_text or "100" in level_text:
            target_vol = 1.0
            text_response = "Volume set to maximum."
        elif "medium" in level_text or "normal" in level_text or "50" in level_text:
            target_vol = 0.5
            text_response = "Volume set to medium."
        elif "low" in level_text or "quiet" in level_text or "10" in level_text:
            target_vol = 0.1
            text_response = "Volume set to low."
        elif "mute" in level_text or "silent" in level_text or "off" in level_text:
            target_vol = 0.0
            text_response = "Audio muted."
        else:
            # Smart Number Extractor (e.g. "Set volume to 75")
            import re
            nums = re.findall(r'\d+', level_text)
            if nums:
                val = int(nums[0])
                if val > 100: val = 100
                target_vol = val / 100.0
                text_response = f"Volume set to {val} percent."
            else:
                target_vol = 0.5
                text_response = "Volume set to medium."
        
        # Apply the volume
        volume.SetMasterVolumeLevelScalar(target_vol, None)
        return text_response

    except Exception as e:
        print(f"Volume Error: {e}")
        return "I could not access the audio controls."

# --- 2. SCREEN LIGHT (Virtual Lamp) ---
def set_screen_light(state):
    try:
        if state == "ON":
            sbc.set_brightness(100)
            return "Screen brightness maximized."
        else:
            sbc.set_brightness(10) # 10% is dim enough to be dark but readable
            return "Screen brightness dimmed."
    except:
        return "Error controlling screen."

# --- 3. KEYBOARD LIGHT ---
def toggle_keyboard_light():
    try:
        pyautogui.press(KEYBOARD_LIGHT_KEY)
        return "Toggled keyboard backlight."
    except:
        return "Error pressing keyboard key."

# --- 4. WINDOWS SETTINGS SHORTCUTS ---
def open_windows_setting(setting_name):
    # Uses Deep Links (ms-settings:) to open exact pages
    if "bluetooth" in setting_name:
        os.system("start ms-settings:bluetooth")
        return "Opening Bluetooth Settings."
    elif "wifi" in setting_name or "network" in setting_name:
        os.system("start ms-settings:network-wifi")
        return "Opening WiFi Settings."
    elif "night" in setting_name:
        os.system("start ms-settings:nightlight")
        return "Opening Night Light Settings."
    elif "hotspot" in setting_name:
        os.system("start ms-settings:network-mobilehotspot")
        return "Opening Hotspot Settings."
    elif "airplane" in setting_name:
        os.system("start ms-settings:network-airplanemode")
        return "Opening Airplane Mode."
    elif "vpn" in setting_name:
        os.system("start ms-settings:network-vpn")
        return "Opening VPN Settings."
    return "Setting page not found."

# --- MAIN CONTROLLER (The Brain calls this) ---
def control_device(device_name, action):
    device_name = device_name.lower()
    action = action.lower() 
    
    # 1. VOLUME
    if "volume" in device_name or "sound" in device_name:
        # We pass the 'action' string (e.g., "full", "low") to the logic
        return set_volume(action)

    # 2. LIGHT (Screen)
    elif "light" in device_name or "screen" in device_name:
        state = "ON" if "on" in action else "OFF"
        devices["light"] = state
        return set_screen_light(state)

    # 3. KEYBOARD
    elif "keyboard" in device_name or "keys" in device_name:
        state = "ON" if "on" in action else "OFF"
        devices["keyboard"] = state
        return toggle_keyboard_light()
        
    # 4. SETTINGS PANELS
    elif "bluetooth" in device_name:
        return open_windows_setting("bluetooth")
    elif "wifi" in device_name:
        return open_windows_setting("wifi")
    elif "night" in device_name:
        return open_windows_setting("night")
    elif "hotspot" in device_name:
        return open_windows_setting("hotspot")
    elif "vpn" in device_name:
        return open_windows_setting("vpn")
            
    return "Device not recognized."

def get_home_status():
    return devices