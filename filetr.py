import json, os, asyncio
from Ralko1.gtrans4_module import TransLate as tr4, LangDetect as ld4
from Ralko1.deep_module import TransLate as trd, LangDetect as ldd

def split_sentences(text):
    import re
    return [s.strip() for s in re.split(r'[.!?]+', text) if s.strip()]

async def main():
    try:
        config = json.load(open("config.json", encoding="utf-8"))

        filename = config["file"]
        lang = config["lang"]
        module = config["module"]
        output = config["output"]
        max_sent = config["sentences"]

        if not os.path.exists(filename):
            print("Файл не знайдено")
            return

        text = open(filename, encoding="utf-8").read()

        print("Файл:", filename)
        print("Розмір:", os.path.getsize(filename))
        print("Символи:", len(text))

        sentences = split_sentences(text)
        print("Речення:", len(sentences))

        if module == "gtrans4":
            detected = await ld4(text)
        else:
            detected = ldd(text)

        print("Мова:", detected)

        final = ". ".join(sentences[:max_sent])

        if module == "gtrans4":
            result = await tr4(final, "auto", lang)
        else:
            result = trd(final, "auto", lang)

        if output == "screen":
            print("\n--- RESULT ---")
            print(result)
        else:
            out = filename.split(".")[0] + "_" + lang + ".txt"
            open(out, "w", encoding="utf-8").write(result)
            print("Ok")

    except Exception as e:
        print("Помилка:", e)

asyncio.run(main())