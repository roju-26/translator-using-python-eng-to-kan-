import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import os

recognizer = sr.Recognizer()

def speak(text):
    print("Assistant:", text)
    tts = gTTS(text=text, lang='en')
    tts.save("voice.mp3")
    playsound("voice.mp3", block=True)
    os.remove("voice.mp3")

def listen():
    with sr.Microphone() as source:
        print("\n🎤 Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        text = recognizer.recognize_google(audio)
        print("You said:", text)
        return text
    except:
        print("❌ Could not understand")
        return ""

# 🔁 Main loop (PRESS KEY TO TALK)
while True:
    input("\n👉 Press ENTER to talk (or type 'exit' + Enter to quit): ")

    command = listen()

    if command.lower() in ["exit", "quit", "stop"]:
        speak("Goodbye")
        break

    if command == "":
        speak("I didn't catch that")
        continue

    response = "You said " + command
    speak(response)
    