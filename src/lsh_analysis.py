"""
1. exact Jaccard similarity using character 3-grams
2. uses LSH S-curve 
3. Computes probability of each document pairs.

:
    t = 160
    r = 8
    b = 20
    threshold τ = 0.7
"""

import os
import math



def read_document(file_path):
    with open(file_path, 'r') as file:
        return file.read().strip()


def generate_character_kgrams(text, k):
    kgrams = set()
    for i in range(len(text) - k + 1):
        kgrams.add(text[i:i + k])
    return kgrams


def jaccard_similarity(set1, set2):
    intersection = set1.intersection(set2)
    union = set1.union(set2)

    if len(union) == 0:
        return 0.0

    return len(intersection) / len(union)


def lsh_probability(s, r, b):

    return 1 - (1 - (s ** r)) ** b



# Main Execution


def main():

    base_path = "../data/minhash"

    documents = {
        "D1": read_document(os.path.join(base_path, "D1.txt")),
        "D2": read_document(os.path.join(base_path, "D2.txt")),
        "D3": read_document(os.path.join(base_path, "D3.txt")),
        "D4": read_document(os.path.join(base_path, "D4.txt")),
    }

    # Generate 3-grams
    grams = {}
    for doc_name, text in documents.items():
        grams[doc_name] = generate_character_kgrams(text, 3)

    doc_names = list(documents.keys())

    # LSH Parameters
    t = 160
    r = 8
    b = 20
    threshold = 0.7

    print("\nLSH Configuration:")
    print(f"Total hash functions (t) = {t}")
    print(f"Rows per band (r) = {r}")
    print(f"Number of bands (b) = {b}")
    print(f"Threshold τ = {threshold}\n")

    print(" LSH Probabilities_3-grams ")

    for i in range(len(doc_names)):
        for j in range(i + 1, len(doc_names)):
            d1 = doc_names[i]
            d2 = doc_names[j]

            s = jaccard_similarity(grams[d1], grams[d2])
            prob = lsh_probability(s, r, b)

            print(f"{d1} vs {d2}")
            print(f"  True Similarity (s) = {s:.4f}")
            print(f"  Probability f(s)   = {prob:.4f}\n")


if __name__ == "__main__":
    main()