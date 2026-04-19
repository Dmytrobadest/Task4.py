import subprocess

subprocess.run([
    "py", "-3.11", "-c",
    """
from Ralko1.gtrans3_module import TransLate, LangDetect, CodeLang

txt = "Доброго дня. Як справи?"
print(txt)
print(LangDetect(txt))
print(TransLate(txt, "auto", "en"))
print(CodeLang("En"))
print(CodeLang("English"))
"""
])