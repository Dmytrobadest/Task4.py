from deep_translator import GoogleTranslator
from langdetect import detect

def TransLate(text, scr, dest):
    try:
        return GoogleTranslator(source=scr, target=dest).translate(text)
    except Exception as e:
        return str(e)

def LangDetect(text, set="all"):
    try:
        lang = detect(text)
        return lang
    except Exception as e:
        return str(e)

def CodeLang(lang):
    return lang