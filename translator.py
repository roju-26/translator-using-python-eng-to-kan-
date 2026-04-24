from googletrans import Translator

translator = Translator()

# Input text
text = "hell Sapna"

# Translate to Kannada (kn)
translated = translator.translate(text, src='en', dest='kn')

print("Translated text in Kannada:", translated.text)