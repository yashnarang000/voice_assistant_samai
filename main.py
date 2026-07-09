# This project is specifically made for Linux, more precisely Arch Linux, and it might not work as well in Windows...

import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import subprocess

# Initialize the Text-to-Speech engine (uses espeak-ng on Linux)
engine = pyttsx3.init()
engine.setProperty('rate', 170) 

def speak(text):
    print(f"Assistant: {text}")
    # Also push a native KDE desktop notification
    kde_notify("Voice Assistant", text)
    engine.say(text)
    engine.runAndWait()

def kde_notify(title, message):
    """Sends a native desktop notification to KDE Plasma."""
    try:
        subprocess.run(["notify-send", "-a", "Voice Assistant", title, message])
    except FileNotFoundError:
        pass

def listen_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.8)
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        command = recognizer.recognize_google(audio, language='en-US')
        print(f"You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        speak("Network error with the speech service.")
        return ""

def process_command(command):
    if not command:
        return True

    if "hello" in command or "hi" in command:
        speak("Hello! Arch is up and running. How can I help?")

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"It is currently {current_time}")

    # --- KDE PLASMA AUTOMATIONS ---
    
    elif "lock my screen" in command or "lock session" in command:
        speak("Locking your session now.")
        # Uses loginctl to securely lock the current KDE session
        os.system("loginctl lock-session")

    elif "open settings" in command or "system settings" in command:
        speak("Opening KDE System Settings.")
        # Launches KDE's native configuration GUI
        subprocess.Popen(["systemsettings"])

    elif "open browser" in command:
        speak("Opening your default browser.")
        # delegates to KDE's default configured browser
        webbrowser.open("https://google.com")

    # --- SYSTEM CONTROL ---
    
    elif "system status" in command or "fetch" in command:
        speak("Checking system uptime.")
        # Triggers a simple system check via notification
        os.system("notify-send 'System Info' \"$(uptime -p)\"")

    elif "stop" in command or "exit" in command:
        speak("Powering down assistant. Systems nominal.")
        return False
        
    else:
        speak("Command not recognized. I can lock your screen, open settings, or check uptime.")
        
    return True

if __name__ == "__main__":
    speak("Assistant online.")
    
    running = True
    while running:
        user_command = listen_command()
        running = process_command(user_command)