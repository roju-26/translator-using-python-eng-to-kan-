import asyncio
from googletrans import Translator
import pyttsx3

engine = pyttsx3.init()

async def main():
    translator = Translator()
    
    text = "how are you?"
    
    translated = await translator.translate(text, src='en', dest='kn')
    
    print("Translated text in Kannada:", translated.text)
    
    engine.say(translated.text)
    engine.runAndWait()

asyncio.run(main())