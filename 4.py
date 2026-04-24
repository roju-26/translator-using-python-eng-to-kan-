import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os
import time
# Initialize recognizer
recognizer = sr.Recognizer()

def speak(text):
    tts = gTTS(text=text, lang='en')
    tts.save("voice.mp3")
    playsound("voice.mp3")
    os.remove("voice.mp3")

def listen():
    with sr.Microphone() as source:
        print("🎤 Speak something...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text
    except:
        print("Sorry, could not understand")
        return ""

# Main loop
while True:
    command = listen()

    if command == "":
        speak("Goodbye")
        break

    response = "You said " + command
    speak(response)

    time.sleep(2)