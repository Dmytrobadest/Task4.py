from Ralko1.deep_module import TransLate, LangDetect

txt = "Добрий день"
print(LangDetect(txt))
print(TransLate(txt, "auto", "en"))