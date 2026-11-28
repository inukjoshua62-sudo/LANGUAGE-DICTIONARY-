"""English to Edo word translator with word prediction."""

import difflib

# Dictionary of 20 English words and their Edo translations
edo = {
    'hello': 'kóyo',
    'thank you': 'ù rú èsé',
    'water': 'amẹ',
    'love': 'ahoẹmwọmwa',
    'house': 'owa',
    'book': 'ebe',
    'food': 'evbaire',
    'sun': 'ovẹn',
    'moon': 'uki',
    'night': 'asọn',
    'fire': 'erhẹn',
    'rain': 'amẹ',
    'tree': 'erhan',
    'fish': 'ehẹn',
    'salt': 'umwẹ',
    'wind': 'ẹhoho',
    'egg': 'ekẹn',
    'rice': 'izẹ',
    'dog': 'awa',
    'cat': 'apusi'
}

# Available languages (only Edo for this assignment)
languages = {
    'edo': edo
}


def predict(word, dictionary):
    """Suggest dictionary words that start with, or look like, the input."""
    suggestions = [w for w in dictionary if w.startswith(word)]
    for match in difflib.get_close_matches(word, dictionary.keys(), n=3, cutoff=0.6):
        if match not in suggestions:
            suggestions.append(match)
    return suggestions[:3]


def main():
    print("Available language: Edo")

    while True:
        choice = input("Select a language to translate to: ").strip().lower()
        if choice in languages:
            dictionary = languages[choice]
            break
        print("Invalid entry! Please type 'Edo'.")

    print("\nType an English word to translate (or 'list' to see all words).")

    while True:
        word = input("English word: ").strip().lower()

        if word == 'list':
            print("Words:", ", ".join(dictionary))
        elif word in dictionary:
            print(f"{word} -> {dictionary[word]}")
            break
        elif word == '':
            print("Please enter a word.")
        else:
            suggestions = predict(word, dictionary)
            if suggestions:
                print(f"'{word}' not found. Did you mean: {', '.join(suggestions)}?")
            else:
                print(f"'{word}' not found. Type 'list' to see available words.")


main()
