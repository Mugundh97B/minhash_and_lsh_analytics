"""
1. Reads MovieLens 100k dataset
2. Creates set of movies per user
3. Computes Jaccard similarity 
4. similarity >= 0.5
"""

import os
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


def main():

    data_path = "../data/ml-100k/u.data"

    print("Loading dataset...")
    user_movies = load_user_movie_sets(data_path)

    print(f"Total users: {len(user_movies)}")

    threshold = 0.5
    similar_pairs = []

    print("Computing exact Jaccard similarities...")

    user_ids = list(user_movies.keys())

    for u1, u2 in combinations(user_ids, 2):
        sim = jaccard_similarity(user_movies[u1], user_movies[u2])

        if sim >= threshold:
            similar_pairs.append((u1, u2, sim))

    print(f"\nNumber of pairs with similarity >= {threshold}: {len(similar_pairs)}")

    # Print first 10 pairs only (avoid huge output)
    print("\nSample similar pairs:")
    for pair in similar_pairs[:10]:
        print(pair)


if __name__ == "__main__":
    main()