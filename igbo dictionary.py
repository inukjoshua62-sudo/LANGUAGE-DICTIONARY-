"""English to Igbo word translator with word prediction."""

import difflib

# Dictionary of 20 English words and their Igbo translations
igbo = {
    'hello': 'ndewo',
    'thank you': 'daalụ',
    'water': 'mmiri',
    'love': 'ịhụnanya',
    'house': 'ụlọ',
    'book': 'akwụkwọ',
    'friend': 'enyi',
    'food': 'nri',
    'sun': 'anyanwụ',
    'moon': 'onwa',
    'night': 'abalị',
    'fire': 'ọkụ',
    'rain': 'mmiri ozuzo',
    'river': 'osimiri',
    'tree': 'osisi',
    'fish': 'azụ',
    'salt': 'nnu',
    'pepper': 'ose',
    'morning': 'ụtụtụ',
    'evening': 'mgbede'
}

# Available languages (only Igbo for this assignment)
languages = {
    'igbo': igbo
}


def predict(word, dictionary):
    """Suggest dictionary words that start with, or look like, the input."""
    suggestions = [w for w in dictionary if w.startswith(word)]
    for match in difflib.get_close_matches(word, dictionary.keys(), n=3, cutoff=0.6):
        if match not in suggestions:
            suggestions.append(match)
    return suggestions[:3]


def main():
    print("Available language: Igbo")

    while True:
        choice = input("Select a language to translate to: ").strip().lower()
        if choice in languages:
            dictionary = languages[choice]
            break
        print("Invalid entry! Please type 'Igbo'.")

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
