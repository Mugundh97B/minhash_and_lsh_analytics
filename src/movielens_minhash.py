"""

1. Loads MovieLens 100k dataset
2. Jaccard pairs >= 0.5
3. Computes MinHash approximation for:
4. Calculates: False Positives, False Negatives
5. Repeats each experiment 5 times
6. Reports average FP and FN
"""

import os
import random
import hashlib
from itertools import combinations


def load_user_movie_sets(file_path):
    user_movies = {}

    with open(file_path, 'r') as file:
        for line in file:
            parts = line.strip().split('\t')
            user_id = int(parts[0])
            movie_id = int(parts[1])

            if user_id not in user_movies:
                user_movies[user_id] = set()

            user_movies[user_id].add(movie_id)

    return user_movies


def jaccard_similarity(set1, set2):
    intersection = set1 & set2
    union = set1 | set2

    if len(union) == 0:
        return 0.0

    return len(intersection) / len(union)


def stable_hash(x):
    return int(hashlib.sha1(str(x).encode()).hexdigest(), 16)


def generate_hash_functions(t, max_val):
    p = 4294967311
    hash_params = []

    for _ in range(t):
        a = random.randint(1, max_val)
        b = random.randint(0, max_val)
        hash_params.append((a, b))

    return hash_params, p


def compute_minhash_signature(movie_set, hash_params, p):
    signature = []

    for (a, b) in hash_params:
        min_hash = float('inf')

        for movie in movie_set:
            x = stable_hash(movie)
            hash_value = (a * x + b) % p

            if hash_value < min_hash:
                min_hash = hash_value

        signature.append(min_hash)

    return signature


def estimate_similarity(sig1, sig2):
    matches = sum(1 for i in range(len(sig1)) if sig1[i] == sig2[i])
    return matches / len(sig1)



# Main Experiment

def main():

    data_path = "../data/ml-100k/u.data"

    print("Loading dataset...")
    user_movies = load_user_movie_sets(data_path)
    user_ids = list(user_movies.keys())

    threshold = 0.5

    print("Computing exact similar pairs...")
    exact_pairs = set()

    for u1, u2 in combinations(user_ids, 2):
        sim = jaccard_similarity(user_movies[u1], user_movies[u2])
        if sim >= threshold:
            exact_pairs.add((u1, u2))

    print(f"Exact pairs >= 0.5: {len(exact_pairs)}\n")

    t_values = [50, 100, 200]

    for t in t_values:

        print(f"\n t = {t} ")

        fp_total = 0
        fn_total = 0

        for run in range(5):

            print(f"Run {run+1}...")

            hash_params, p = generate_hash_functions(t, 20000)

            signatures = {}

            for user in user_ids:
                signatures[user] = compute_minhash_signature(
                    user_movies[user],
                    hash_params,
                    p
                )

            estimated_pairs = set()

            for u1, u2 in combinations(user_ids, 2):
                sim_est = estimate_similarity(signatures[u1], signatures[u2])
                if sim_est >= threshold:
                    estimated_pairs.add((u1, u2))

            false_positives = len(estimated_pairs - exact_pairs)
            false_negatives = len(exact_pairs - estimated_pairs)

            fp_total += false_positives
            fn_total += false_negatives

            print(f"   FP: {false_positives}, FN: {false_negatives}")

        print(f"\nAverage FP: {fp_total/5:.2f}")
        print(f"Average FN: {fn_total/5:.2f}")


if __name__ == "__main__":
    main()