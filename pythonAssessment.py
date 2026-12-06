import re
from collections import Counter
from pathlib import Path


def _words(text):
    return re.findall(r"[^\W_]+(?:['’][^\W_]+)*", text.casefold())


def count_specific_word(text, word):
    """Count case-insensitive, whole-word matches in text."""
    search_words = _words(word)
    if not search_words:
        return 0
    count = 0
    for w in _words(text):
        if w == search_words[0]:
            count += 1
    return count


def identify_most_common_word(text):
    """Return the most frequent normalized word, or None when there are none."""
    words = _words(text)
    if not words:
        return None
    else:
        return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text):
    """Return the average word length, excluding punctuation."""
    words = _words(text)
    if not words:
        return 0.0
    else:
        total_letters = 0
        i = 0
        while i < len(words):
            total_letters += len(words[i].replace("'", "").replace("’", ""))
            i += 1
        return total_letters / len(words)


def count_paragraphs(text):
    """Count non-empty blocks separated by one or more blank lines."""
    stripped_text = text.strip()
    if not stripped_text:
        return 1
    return len(re.split(r"\n\s*\n", stripped_text))


def count_sentences(text):
    """Count sentence-ending punctuation groups; empty text is one."""
    if not text.strip():
        return 1
    return len(re.findall(r"[.!?]+", text))


def main():
    article_path = Path(__file__).with_name("article.txt")
    article_text = article_path.read_text(encoding="utf-8")
    search_word = input("Enter a word to count in the article: ").strip()

    print(f"Occurrences of '{search_word}': {count_specific_word(article_text, search_word)}")
    print(f"Most common word: {identify_most_common_word(article_text)}")
    print(f"Average word length: {calculate_average_word_length(article_text):.2f}")
    print(f"Paragraph count: {count_paragraphs(article_text)}")
    print(f"Sentence count: {count_sentences(article_text)}")


if __name__ == "__main__":
    main()
