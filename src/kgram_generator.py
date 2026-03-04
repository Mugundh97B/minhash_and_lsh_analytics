"""
1. Character 2-grams
2. Character 3-grams
3. Word 2-grams
"""

import os


def read_document(file_path):
    with open(file_path, 'r') as file:
        content = file.read().strip()
    return content


def generate_character_kgrams(text, k):
    kgrams = set()
    for i in range(len(text) - k + 1):
        gram = text[i:i + k]
        kgrams.add(gram)
    return kgrams


def generate_word_kgrams(text, k):
    words = text.split()
    kgrams = set()
    for i in range(len(words) - k + 1):
        gram = " ".join(words[i:i + k])
        kgrams.add(gram)
    return kgrams


def jaccard_similarity(set1, set2):
    intersection = set1.intersection(set2)
    union = set1.union(set2)

    if len(union) == 0:
        return 0.0

    return len(intersection) / len(union)


def main():

    base_path = "../data/minhash"

    documents = {
        "D1": read_document(os.path.join(base_path, "D1.txt")),
        "D2": read_document(os.path.join(base_path, "D2.txt")),
        "D3": read_document(os.path.join(base_path, "D3.txt")),
        "D4": read_document(os.path.join(base_path, "D4.txt")),
    }

    # Store k-grams
    char_2grams = {}
    char_3grams = {}
    word_2grams = {}

    for doc_name, text in documents.items():
        char_2grams[doc_name] = generate_character_kgrams(text, 2)
        char_3grams[doc_name] = generate_character_kgrams(text, 3)
        word_2grams[doc_name] = generate_word_kgrams(text, 2)

    doc_names = list(documents.keys())

    print("\n Character 2-gram Similarities")
    for i in range(len(doc_names)):
        for j in range(i + 1, len(doc_names)):
            d1 = doc_names[i]
            d2 = doc_names[j]
            score = jaccard_similarity(char_2grams[d1], char_2grams[d2])
            print(f"{d1} vs {d2} = {score:.4f}")

    print("\n Character 3-gram Similarities ")
    for i in range(len(doc_names)):
        for j in range(i + 1, len(doc_names)):
            d1 = doc_names[i]
            d2 = doc_names[j]
            score = jaccard_similarity(char_3grams[d1], char_3grams[d2])
            print(f"{d1} vs {d2} = {score:.4f}")

    print("\n Word 2-gram Similarities ")
    for i in range(len(doc_names)):
        for j in range(i + 1, len(doc_names)):
            d1 = doc_names[i]
            d2 = doc_names[j]
            score = jaccard_similarity(word_2grams[d1], word_2grams[d2])
            print(f"{d1} vs {d2} = {score:.4f}")


if __name__ == "__main__":
    main()