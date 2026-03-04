"""

This script:
1. Generates character 3-grams
2. Constructs MinHash signatures
3. Estimates Jaccard similarity between D1 and D2
   for different values of t
"""

import os
import random
import hashlib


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
    return len(intersection) / len(union)



# Hash Utilities


def stable_hash(gram):
  
    hash_object = hashlib.sha1(gram.encode())
    hex_dig = hash_object.hexdigest()
    return int(hex_dig, 16)


def generate_hash_functions(t, max_val):

    p = 4294967311  # large prime
    hash_params = []

    for _ in range(t):
        a = random.randint(1, max_val)
        b = random.randint(0, max_val)
        hash_params.append((a, b))

    return hash_params, p


def compute_minhash_signature(kgram_set, hash_params, p):

    signature = []

    for (a, b) in hash_params:
        min_hash = float('inf')

        for gram in kgram_set:
            x = stable_hash(gram)
            hash_value = (a * x + b) % p

            if hash_value < min_hash:
                min_hash = hash_value

        signature.append(min_hash)

    return signature


def estimate_similarity(sig1, sig2):

    match_count = 0
    for i in range(len(sig1)):
        if sig1[i] == sig2[i]:
            match_count += 1

    return match_count / len(sig1)



# Main Execution

def main():

    base_path = "../data/minhash"

    D1 = read_document(os.path.join(base_path, "D1.txt"))
    D2 = read_document(os.path.join(base_path, "D2.txt"))

    D1_3grams = generate_character_kgrams(D1, 3)
    D2_3grams = generate_character_kgrams(D2, 3)

    exact_jaccard = jaccard_similarity(D1_3grams, D2_3grams)
    print(f"\nExact Jaccard Similarity (3-grams) = {exact_jaccard:.4f}")

    t_values = [20, 60, 150, 300, 600]

    for t in t_values:

        print(f"\n  Using t = {t} hash functions ")

        hash_params, p = generate_hash_functions(t, 20000)

        sig1 = compute_minhash_signature(D1_3grams, hash_params, p)
        sig2 = compute_minhash_signature(D2_3grams, hash_params, p)

        approx_similarity = estimate_similarity(sig1, sig2)

        print(f"Estimated Jaccard = {approx_similarity:.4f}")


if __name__ == "__main__":
    main()