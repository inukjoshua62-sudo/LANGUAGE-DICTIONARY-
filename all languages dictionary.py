import json
import os
from tkinter import *

# load all the language files from the languages folder
languages = {}
for name in os.listdir("languages"):
    if name.endswith(".json"):
        file = open("languages/" + name, encoding="utf-8")
        languages[name[:-5]] = json.load(file)


def translate():
    word = box.get().lower()
    key = None
    if from_lang.get() == "en":
        key = word
    else:
        for english, other in languages[from_lang.get()].items():
            if other.lower() == word:
                key = english
    result.config(text=languages[to_lang.get()].get(key, "Not found"))


window = Tk()
window.title("Translator")

from_lang = StringVar(window, "en")
to_lang = StringVar(window, "fr")

OptionMenu(window, from_lang, *languages).pack()
OptionMenu(window, to_lang, *languages).pack()

box = Entry(window)
box.pack()

Button(window, text="Translate", command=translate).pack()

result = Label(window, text="")
result.pack()

window.mainloop()
    
