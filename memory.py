import json
import os

MEMORY_FILE = "memory.json"

def load_memory():
    # If the notebook doesn't exist, create an empty one
    if not os.path.exists(MEMORY_FILE):
        return {}
    
    try:
        with open(MEMORY_FILE, 'r') as f:
            return json.load(f)
    except:
        return {}

def save_memory(key, value):
    data = load_memory()
    data[key] = value
    with open(MEMORY_FILE, 'w') as f:
        json.dump(data, f, indent=4)
    print(f"Memory: Saved {key} = {value}")

def get_memory_string():
    # Turns the database into a text summary for Gemini
    data = load_memory()
    if not data:
        return ""
    
    text = "Here are facts you know about the user (use these to answer):\n"
    for key, val in data.items():
        text += f"- {key}: {val}\n"
    return text

# Test it
if __name__ == "__main__":
    save_memory("User Name", "Iron Man")
    print(get_memory_string())