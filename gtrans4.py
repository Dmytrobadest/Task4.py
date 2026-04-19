import asyncio
from Ralko1.gtrans4_module import TransLate, LangDetect

async def main():
    txt = "Добрий день"
    print(await LangDetect(txt))
    print(await TransLate(txt, "auto", "en"))

asyncio.run(main())