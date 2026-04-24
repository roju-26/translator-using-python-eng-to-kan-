import asyncio
from googletrans import Translator
from gtts import gTTS
from playsound import playsound

async def main():
    translator = Translator()

    text = "Hello Sapna"
    
    translated = await translator.translate(text, src='en', dest='kn')

    print("Kannada:", translated.text)

    tts = gTTS(text=translated.text, lang='kn')
    tts.save("output.mp3")

    playsound("output.mp3")

asyncio.run(main())