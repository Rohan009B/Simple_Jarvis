import datetime
import os
import sys
import pyautogui
import time
import pyttsx3  # pip install pyttsx3
import speech_recognition as sr  # pip install SpeechRecognition

def initialize_engine():
    engine = pyttsx3.init("sapi5")  # Initialize the text-to-speech engine
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[1].id)  # Set the voice (you can try voices[0] too)
    engine.setProperty("rate", 150)  # Set the speech rate to 150 words per minute
    engine.setProperty("volume", 1.0)  # Set the volume to maximum
    return engine

def speck(text):
    engine = initialize_engine()
    engine.say(text)
    engine.runAndWait()

def command():
    r = sr.Recognizer()
    r.pause_threshold = 1.0
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)  # Adjust for ambient noise
        print("Listening...", end="", flush=True)  # Indicate that the program is listening for audio input
        r.pause_threshold=1.0  # Set the pause threshold for speech recognition
        r.phrease_threshold = 0.5  # Set the phrase threshold for speech recognition
        r.sumple_rate = 44100  # Set the sample rate for the microphone
        r.dymamic_energy_threshold = True  # Enable dynamic energy threshold
        r.operation_timeout = 5  # Set the operation timeout for speech recognition
        r.non_speaking_duration = 0.5  # Set the non-speaking duration for speech recognition
        r.dynamic_energy_adjustment = 2  # Enable dynamic energy adjustment
        r.energy_threshold = 4000  # Set the energy threshold for speech recognition
        r.phrase_time_limit = 0.8  # Set the pause threshold for speech recognition
        # print(sr.Microphone.list_microphone_names())  # List available microphones
        audio = r.listen(source)  # Listen for audio input
    try:
        print("\r", end="", flush=True)  # Clear the "Listening..." message
        print("Recognizing...", end="", flush=True)  # Indicate that the program is recognizing speech
        query = r.recognize_google(audio, language="en-in")
        print("\r", end="", flush=True)
        print(f"You said: {query}")
    except Exception as e:
        print("Sorry, I did not understand that. Please try again.")
        return None
    return query # Return the recognized command in lowercase

def cal_day():
    day = datetime.datetime.now().weekday() + 1
    day_dict = {
        1: "Monday",
        2: "Tuesday",
        3: "Wednesday",
        4: "Thursday",
        5: "Friday",
        6: "Saturday",
        7: "Sunday"
    }
    if day in day_dict.keys():
        day_of_week = day_dict[day]
        print(f"Today is {day_of_week}.")
    return day_of_week
  
def  wishMe():
    hour = int(datetime.datetime.now().hour)
    t= time.strftime("%H:%M:%S")
    day = cal_day()

    if hour < 0 and hour <= 12 and ('AM' in t or 'am' in t):
        speck(f"Good morning Rohan! It's {t} on {day}.")
    elif hour < 12 and hour < 18 and ('PM' in t or 'pm' in t):
        speck(f"Good afternoon Rohan! It's {t} on {day}.")
    else:
        speck(f"Good evening Rohan! It's {t} on {day}.")

def social_media(query):
    if 'facebook' in query or 'fb' in query:
        speck("Opening Facebook for you.")
        import webbrowser
        webbrowser.open("https://www.facebook.com")
    elif 'whatsapp' in query or 'wp' in query:
        speck("Opening WhatsApp for you.")
        import webbrowser
        webbrowser.open("https://web.whatsapp.com")
    elif 'instagram' in query or 'insta' in query:
        speck("Opening Instagram for you.")
        import webbrowser
        webbrowser.open("https://www.instagram.com")
    else:
        speck("Sorry, I didn't recognize the social media platform. Please try again.")

def schedule():
    day = cal_day().lower()
    print(f"Detected day: {day}")  # Debugging line

    speck("College Today's Schedule is")

    week = {
        "monday": "Time Table is 3 lectures and 2 labs",
        "tuesday": "Time Table is 3 lectures and 2 labs",
        "wednesday": "Time Table is 3 lectures and 2 labs",
        "thursday": "Time Table is 3 lectures and 2 labs",
        "friday": "Time Table is 3 lectures and 2 labs",
        "saturday": "Time Table is 3 lectures and 2 labs",
        "sunday": "Time Table is 3 lectures and 2 labs",
    }

    if day in week:
        speck(week[day])
    else:
        speck("Sorry, I couldn't determine today's schedule.")

def openApp(command):
    if "calculator" in command.lower():
        speck("Opening your Calculator")
        os.system("start calc")  # Works universally on Windows
    elif "notepad" in command.lower():
        speck("Opening Notepad")
        os.system("start notepad")  # More portable than using a hardcoded path

import os

def closeApp(command):
    command = command.lower()

    if "calculator" in command:
        speck("Closing Calculator")
        os.system("taskkill /f /im Calculator.exe")  # Windows 10/11 uses Calculator.exe

    elif "notepad" in command:
        speck("Closing Notepad")
        os.system("taskkill /f /im notepad.exe")

    elif "paint" in command:
        speck("Closing Paint")
        os.system("taskkill /f /im mspaint.exe")

    elif "word" in command:
        speck("Closing Microsoft Word")
        os.system("taskkill /f /im WINWORD.EXE")

    elif "chrome" in command:
        speck("Closing Chrome")
        os.system("taskkill /f /im chrome.exe")

    else:
        speck("Sorry, I couldn't recognize the app to close.")

if __name__ == "__main__":
    # wishMe()
    while True:
        # query = command().lower()  # Continuously listen for commands
        # print(f"Command received: {query}")
        query = input("Enter command: ")  # For testing purposes, use input instead of voice command
        if ('facebook' in query or 'fb' in query) or ('whatsapp' in query or 'wp' in query) or ('instagram' in query or 'insta' in query):
            social_media(query)
        elif("university timetable" in query or "schedule" in query):
            schedule()

        elif ("volume up" in query) or ("increase volume" in query):
            pyautogui.press("volumeup")
            speck("Volume increased")
        elif ("volume down" in query) or ("decrease volume" in query):
            pyautogui.press("volumedown")
            speck("Volume decreased")
        elif ("volume mute" in query) or ("muted volume" in query):
            pyautogui.press("volumemute")
            speck("Volume muted")

        elif("Open calculator" in query) or ("open notepad" in query) :
            openApp(query)
        
        elif("close calculator" in query) or ("close notepad" in query) :
            closeApp(query)
        elif "exit" in query:
            sys.exit()

# speck("Hello, I am your assistant. How can I help you today?")

