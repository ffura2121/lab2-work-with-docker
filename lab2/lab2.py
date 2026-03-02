import sys
from googletrans import Translator, LANGUAGES, LANGCODES

translator = Translator()

txt = (input("Введіть текст який ви хочете перекласти: "))
lang = (input("\nВведіть мову на яку хочете перевести\n\nВи можете написати на латиниці назву мови, або код мови\nПриклад (English/english or EN/En/en): "))


def LangDetect(txt):
    
    result = translator.detect(txt)
    what_lang = result.lang
    confidence = result.confidence
    result = print(f"\nМова тексту: {what_lang}; Ймовірність правильності визначення мови: {confidence}\n")
    return what_lang, confidence


def TransLate(txt, lang):
    if lang.lower() not in LANGUAGES and LANGCODES:
        print("Помилка: Не вірна назва або код мови!")
        sys.exit()

        
    if not txt.isdigit() and not lang.isdigit():
        result = translator.translate(text = txt, dest = lang)
        print(f"Переклад: {result.text}\n")
        return
    elif txt.isdigit() and lang.isdigit():
        print("Помилка: Ви намаєтесь перекласти число на число!")
        sys.exit()
    elif txt.isdigit():
        print("Помилка: Ви намаєтесь перекласти числа!")
        sys.exit()
    elif lang.isdigit():
        print("Помилка: Мова перекладу повинна бути рядком!")
        sys.exit()
    

def CodeLang(lang):
    lang = lang.lower()
    if len(lang) == 2:
        full_language = print(LANGUAGES[lang].capitalize())
        return full_language
    else:
        code_language = print(LANGCODES[lang])
        return code_language

LangDetect(txt)
TransLate(txt, lang)
CodeLang(lang)