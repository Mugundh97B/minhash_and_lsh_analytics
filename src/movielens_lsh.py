"""

1. Loads MovieLens dataset
2. Computes exact Jaccard pairs
3. Applies MinHash

test:
Similarity >= 0.6
Similarity >= 0.8
"""

import hashlib
import random
from itertools import combinations
from collections import defaultdict




def load_user_movie_sets(file_path):
    user_movies = {}
    with open(file_path, 'r') as file:
        for line in file:
            user_id, movie_id, _, _ = line.strip().split('\t')
            user_id = int(user_id)
            movie_id = int(movie_id)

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


def generate_hash_functions(t, max_val=20000):
    p = 4294967311
    params = []
    for _ in range(t):
        a = random.randint(1, max_val)
        b = random.randint(0, max_val)
        params.append((a, b))
    return params, p


def compute_minhash_signature(movie_set, hash_params, p):
    signature = []
    for (a, b) in hash_params:
        min_hash = float('inf')
        for movie in movie_set:
            x = stable_hash(movie)
            value = (a * x + b) % p
            if value < min_hash:
                min_hash = value
        signature.append(min_hash)
    return signature


def apply_lsh(signatures, r, b):

    buckets = defaultdict(list)

    for user_id, signature in signatures.items():
        for band in range(b):
            start = band * r
            end = start + r
            band_slice = tuple(signature[start:end])
            buckets[(band, band_slice)].append(user_id)

    candidate_pairs = set()

    for bucket_users in buckets.values():
        if len(bucket_users) > 1:
            for u1, u2 in combinations(bucket_users, 2):
                if u1 < u2:
                    candidate_pairs.add((u1, u2))
                else:
                    candidate_pairs.add((u2, u1))

    return candidate_pairs



# Main Experiment


def run_experiment(user_movies, similarity_threshold, t, r, b):

    user_ids = list(user_movies.keys())

    # Compute exact pairs
    exact_pairs = set()
    for u1, u2 in combinations(user_ids, 2):
        sim = jaccard_similarity(user_movies[u1], user_movies[u2])
        if sim >= similarity_threshold:
            exact_pairs.add((u1, u2))

    fp_total = 0
    fn_total = 0

    for run in range(5):

        hash_params, p = generate_hash_functions(t)

        signatures = {}
        for user in user_ids:
            signatures[user] = compute_minhash_signature(
                user_movies[user],
                hash_params,
                p
            )

        candidate_pairs = apply_lsh(signatures, r, b)

        # Verify candidates
        estimated_pairs = set()
        for u1, u2 in candidate_pairs:
            sim = jaccard_similarity(user_movies[u1], user_movies[u2])
            if sim >= similarity_threshold:
                estimated_pairs.add((u1, u2))

        false_positives = len(candidate_pairs - exact_pairs)
        false_negatives = len(exact_pairs - estimated_pairs)

        fp_total += false_positives
        fn_total += false_negatives

        print(f"   Run {run+1}: FP={false_positives}, FN={false_negatives}")

    print(f"\nAverage FP: {fp_total/5:.2f}")
    print(f"Average FN: {fn_total/5:.2f}")


def main():

    print("Loading dataset...")
    user_movies = load_user_movie_sets("../data/ml-100k/u.data")

    configurations = [
        (50, 5, 10),
        (100, 5, 20),
        (200, 5, 40),
        (200, 10, 20)
    ]

    for similarity_threshold in [0.6, 0.8]:

        print("\n")
        print(f"Similarity Threshold = {similarity_threshold}")
        

        for (t, r, b) in configurations:
            print(f"\nConfiguration: t={t}, r={r}, b={b}")
            run_experiment(user_movies, similarity_threshold, t, r, b)


if __name__ == "__main__":
    main()