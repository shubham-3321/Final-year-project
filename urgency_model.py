from deep_translator import GoogleTranslator

text = "મારા કોચમાં એસી કામ કરતું નથી"

translated = GoogleTranslator(source='auto', target='en').translate(text)

print("Translated:", translated)