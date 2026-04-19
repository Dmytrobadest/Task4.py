import sys
from googletrans import Translator, LANGUAGES

if sys.version_info >= (3, 13):
    raise Exception("Використовуйте Python 3.11 для цього модуля")

tr = Translator()

def TransLate(text, scr, dest):
    try:
        return tr.translate(text, src=scr, dest=dest).text
    except Exception as e:
        return str(e)

def LangDetect(text, set="all"):
    try:
        res = tr.detect(text)
        if set == "lang":
            return res.lang
        elif set == "confidence":
            return str(res.confidence)
        return f"{res.lang}, {res.confidence}"
    except Exception as e:
        return str(e)

def CodeLang(lang):
    lang = lang.lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang]
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
    return "Error"