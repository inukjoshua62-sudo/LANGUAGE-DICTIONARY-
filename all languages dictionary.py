"""English to Nigerian languages translator with word prediction.

Languages: Ibibio, Igbo, Yoruba, Hausa and Edo.
Choose one language, or type 'all' to translate into every language at once.
"""

ibibio = {
    'hello': 'mesiere', 'thank you': 'sọsọñọ', 'water': 'mmọọñ', 'love': 'ima',
    'house': 'ufọk', 'book': 'ñwed', 'friend': 'ufan', 'food': 'udia',
    'sun': 'utịn', 'moon': 'afiọñ', 'night': 'akonayio', 'fire': 'ikañ',
    'rain': 'edịm', 'river': 'inyang', 'tree': 'eto', 'fish': 'iyak',
    'salt': 'inúñg', 'pepper': 'ntuen', 'morning': 'ubakusen', 'evening': 'mbubieyio'
}

igbo = {
    'hello': 'ndewo', 'thank you': 'daalụ', 'water': 'mmiri', 'love': 'ịhụnanya',
    'house': 'ụlọ', 'book': 'akwụkwọ', 'friend': 'enyi', 'food': 'nri',
    'sun': 'anyanwụ', 'moon': 'onwa', 'night': 'abalị', 'fire': 'ọkụ',
    'rain': 'mmiri ozuzo', 'river': 'osimiri', 'tree': 'osisi', 'fish': 'azụ',
    'salt': 'nnu', 'pepper': 'ose', 'morning': 'ụtụtụ', 'evening': 'mgbede'
}

yoruba = {
    'hello': 'báwo ni', 'thank you': 'ẹ ṣé', 'water': 'omi', 'love': 'ìfẹ́',
    'house': 'ilé', 'book': 'ìwé', 'friend': 'ọ̀rẹ́', 'food': 'oúnjẹ',
    'sun': 'oòrùn', 'moon': 'òṣùpá', 'night': 'òru', 'fire': 'iná',
    'rain': 'òjò', 'river': 'odò', 'tree': 'igi', 'fish': 'ẹja',
    'salt': 'iyọ̀', 'pepper': 'ata', 'morning': 'òwúrọ̀', 'evening': 'ìrọ̀lẹ́'
}

hausa = {
    'hello': 'sannu', 'thank you': 'na gode', 'water': 'ruwa', 'love': 'soyayya',
    'house': 'gida', 'book': 'littafi', 'friend': 'aboki', 'food': 'abinci',
    'sun': 'rana', 'moon': 'wata', 'night': 'dare', 'fire': 'wuta',
    'rain': 'ruwan sama', 'river': 'kogi', 'tree': 'itace', 'fish': 'kifi',
    'salt': 'gishiri', 'pepper': 'barkono', 'morning': 'safiya', 'evening': 'yamma'
}

edo = {
    'hello': 'kóyo', 'thank you': 'ù rú èsé', 'water': 'amẹ', 'love': 'ahoẹmwọmwa',
    'house': 'owa', 'book': 'ebe', 'food': 'evbaire', 'sun': 'ovẹn',
    'moon': 'uki', 'night': 'asọn', 'fire': 'erhẹn', 'rain': 'amẹ',
    'tree': 'erhan', 'fish': 'ehẹn', 'salt': 'umwẹ', 'wind': 'ẹhoho',
    'egg': 'ekẹn', 'rice': 'izẹ', 'dog': 'awa', 'cat': 'apusi'
}

# Available languages
languages = {
    'ibibio': ibibio,
    'igbo': igbo,
    'yoruba': yoruba,
    'hausa': hausa,
    'edo': edo
}


def is_subsequence(small, big):
    """Check whether the letters of 'small' appear in 'big' in the same order."""
    position = 0
    for letter in big:
        if position < len(small) and letter == small[position]:
            position += 1
    return position == len(small)


def predict(word, words):
    """Suggest words that start with, or look like, the input."""
    suggestions = []

    # 1. Words that start with what the user typed
    for w in words:
        if w.startswith(word):
            suggestions.append(w)

    # 2. Words that contain the typed letters in order (e.g. 'wtr' -> water)
    for w in words:
        if w not in suggestions and is_subsequence(word, w):
            suggestions.append(w)

    # 3. Same-length words with at most one wrong letter (e.g. 'watar' -> water)
    for w in words:
        if w not in suggestions and len(w) == len(word):
            wrong = 0
            for i in range(len(w)):
                if w[i] != word[i]:
                    wrong += 1
            if wrong <= 1:
                suggestions.append(w)

    return suggestions[:3]


def main():
    names = [name.capitalize() for name in languages]
    print("Available languages: " + ", ".join(names) + ", All")

    while True:
        choice = input("Select a language to translate to: ").strip().lower()
        if choice == 'all':
            selected = list(languages)
            break
        if choice in languages:
            selected = [choice]
            break
        print("Invalid entry! Please choose one of the languages above or 'All'.")

    # Every English word known to the selected language(s)
    all_words = []
    for lang in selected:
        for w in languages[lang]:
            if w not in all_words:
                all_words.append(w)

    print("\nType an English word to translate (or 'list' to see all words).")

    while True:
        word = input("English word: ").strip().lower()

        if word == 'list':
            print("Words:", ", ".join(all_words))
        elif word in all_words:
            print()
            for lang in selected:
                translation = languages[lang].get(word, '(not available)')
                print(f"{lang.capitalize():<8} : {translation}")
            break
        elif word == '':
            print("Please enter a word.")
        else:
            suggestions = predict(word, all_words)
            if suggestions:
                print(f"'{word}' not found. Did you mean: {', '.join(suggestions)}?")
            else:
                print(f"'{word}' not found. Type 'list' to see available words.")


main()
