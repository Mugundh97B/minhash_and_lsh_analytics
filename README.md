
# MinHash and Locality Sensitive Hashing for Similarity Detection

This repository contains the implementation for **MinHashing and Locality Sensitive Hashing**.  
The project explores scalable similarity detection using **k-grams, Jaccard similarity, MinHash signatures, and Locality Sensitive Hashing (LSH)**.

The implementation includes:

- Exact Jaccard similarity computation
- MinHash approximation
- Locality Sensitive Hashing (LSH)
- Experiments on the **MovieLens 100K dataset**

The goal is to demonstrate efficient similarity detection for both **text documents and large datasets**.

---

# Project Structure

```

minhash_and_lsh_analytics
│
├── data
│   ├── minhash
│   │   ├── D1.txt
│   │   ├── D2.txt
│   │   ├── D3.txt
│   │   └── D4.txt
│   │
│   └── ml-100k
│       └── MovieLens dataset
│
├── src
│   ├── kgram_generator.py
│   ├── minhash_signature.py
│   ├── lsh_analysis.py
│   ├── movielens_exact.py
│   ├── movielens_minhash.py
│   └── movielens_lsh.py
│
├── reports
│   └── m25de1037_CSL7110 _ Assignment_2.pdf
│
├── README.md
└── .gitignore

````



# Environment Setup

The project was developed using **Python 3.10** inside a **Conda environment**.





Create the Conda environment:

```bash
conda create -n minhash_env python=3.10
````

Activate the environment:

```bash
conda activate minhash_env
```

Install required libraries:

```bash
pip install numpy pandas tqdm
```




# Dataset Setup

Two datasets are used in this project.

## 1. Documents

The following files are used for k-gram and MinHash experiments:

```

data/minhash/
D1.txt
D2.txt
D3.txt
D4.txt

```


##  MovieLens Dataset

The **MovieLens 100K dataset** is used for large-scale MinHash and LSH experiments.

Download from:

```
https://files.grouplens.org/datasets/movielens/ml-100k.zip
```



The used in here  is:



user_id movie_id rating timestamp

```

Only **user_id and movie_id** are used.

---

# Running the Experiments

Navigate to the source directory:

```bash
cd src
```



# 1. K-Gram Generation and Exact Jaccard

Generate character and word k-grams and compute exact similarities.

This script computes:

* Character 2-grams
* Character 3-grams
* Word 2-grams
* Jaccard similarity for all document pairs



# 2. MinHash Signature Estimation

Estimate similarity between documents using MinHash signatures.

```bash
python minhash_signature.py
```



# 3. LSH Probability Analysis

Compute LSH probability using the S-curve formula:



```bash
python lsh_analysis.py
```

---

# 4. Exact Similarity on MovieLens Dataset

Compute exact Jaccard similarity between users.

```bash
python movielens_exact.py
```

Outputs:

* number of user pairs with similarity ≥ 0.5
* sample pairs

---

# 5. MinHash Approximation on MovieLens

Run MinHash experiments on the MovieLens dataset.

```bash
python movielens_minhash.py
```

Experiments are performed with:

```

t = 50
t = 100
t = 200

```

Each experiment runs **5 trials** and reports:

* False Positives
* False Negatives
* Average values

---

# 6. Locality Sensitive Hashing on MovieLens

Run LSH experiments to find candidate similar users.

```bash
python movielens_lsh.py
```

Configurations tested:

```

t = 50, r = 5, b = 10
t = 100, r = 5, b = 20
t = 200, r = 5, b = 40
t = 200, r = 10, b = 20

```

Thresholds evaluated:

```

similarity ≥ 0.6
similarity ≥ 0.8

```

---

# Key Concepts Implemented

This project demonstrates:

* Shingling and k-gram generation
* Exact Jaccard similarity
* MinHash signature computation
* Hash family construction
* Locality Sensitive Hashing (LSH)
* Candidate pair detection
* Large-scale similarity analysis

---

# Results Summary

Key observations from the experiments:

* MinHash estimates converge to the exact Jaccard similarity as the number of hash functions increases.
* Increasing the number of hash functions reduces estimation variance.
* Proper LSH band configuration significantly reduces false positives.
* The configuration

```

t = 200
r = 10
b = 20

```

produced the best balance between precision and recall.

---
