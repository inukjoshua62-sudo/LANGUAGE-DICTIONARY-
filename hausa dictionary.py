"""English to Hausa word translator with word prediction."""

import difflib

# Dictionary of 20 English words and their Hausa translations
hausa = {
    'hello': 'sannu',
    'thank you': 'na gode',
    'water': 'ruwa',
    'love': 'soyayya',
    'house': 'gida',
    'book': 'littafi',
    'friend': 'aboki',
    'food': 'abinci',
    'sun': 'rana',
    'moon': 'wata',
    'night': 'dare',
    'fire': 'wuta',
    'rain': 'ruwan sama',
    'river': 'kogi',
    'tree': 'itace',
    'fish': 'kifi',
    'salt': 'gishiri',
    'pepper': 'barkono',
    'morning': 'safiya',
    'evening': 'yamma'
}

# Available languages (only Hausa for this assignment)
languages = {
    'hausa': hausa
}


def predict(word, dictionary):
    """Suggest dictionary words that start with, or look like, the input."""
    suggestions = [w for w in dictionary if w.startswith(word)]
    for match in difflib.get_close_matches(word, dictionary.keys(), n=3, cutoff=0.6):
        if match not in suggestions:
            suggestions.append(match)
    return suggestions[:3]


def main():
    print("Available language: Hausa")

    while True:
        choice = input("Select a language to translate to: ").strip().lower()
        if choice in languages:
            dictionary = languages[choice]
            break
        print("Invalid entry! Please type 'Hausa'.")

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
