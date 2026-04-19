import asyncio
from googletrans import Translator, LANGUAGES

async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        async with Translator() as tr:
            result = await tr.translate(text, src=scr, dest=dest)
            return result.text
    except Exception as e:
        return str(e)

async def LangDetect(text: str, set: str = "all") -> str:
    try:
        async with Translator() as tr:
            res = await tr.detect(text)
            if set == "lang":
                return res.lang
            elif set == "confidence":
                return str(res.confidence)
            return f"{res.lang}, {res.confidence}"
    except Exception as e:
        return str(e)

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang]
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
    return "Error"