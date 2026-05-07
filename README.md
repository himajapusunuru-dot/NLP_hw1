# CS5760 - Natural Language Processing
## Homework 1 | Q2.2 — Byte Pair Encoding (BPE) Tokenizer

University of Central Missouri (UCM)

---

## 📌 Overview

This project implements a **Byte Pair Encoding (BPE)** tokenizer from scratch in Python. BPE is a subword tokenization algorithm widely used in modern NLP models like GPT, BERT, and T5. It solves the **Out-of-Vocabulary (OOV)** problem by breaking words into smaller, reusable subword units learned from a corpus.

---

## 📁 File Structure

```
├── bpe_learner.py   # BPE tokenizer implementation
└── README.md
```

---

## 🧠 How BPE Works

1. **Initialize** — Split every word into characters and add an end-of-word marker `_`
2. **Count Pairs** — Find the most frequent adjacent token pair in the vocabulary
3. **Merge** — Combine that pair into a single new token
4. **Repeat** — Continue for a set number of merge steps
5. **Tokenize** — Apply learned merges to new/unseen words

### Example
```
'newer' → n e w e r _
        → n e w er_       (merge: e + r_ → er_)
        → n ew er_        (merge: e + w → ew)
        → new er_         (merge: n + ew → new)
```

---

## 🏗️ Class & Methods

### `BPELearner`

| Method | Description |
|--------|-------------|
| `get_vocab(corpus)` | Initializes character-level vocabulary with `_` end-of-word marker |
| `get_stats(vocab)` | Counts frequency of all adjacent token pairs |
| `merge_vocab(pair, vocab)` | Merges the most frequent pair across the entire vocabulary |
| `learn_bpe(corpus, num_merges)` | Runs the full BPE training loop |
| `tokenize(word)` | Tokenizes a new word using the learned merges |

---

## 📊 Training Corpus

```python
corpus = [
    'low'    × 5,
    'lowest' × 2,
    'newer'  × 6,
    'wider'  × 3,
    'new'    × 2
]
```

---

## 🚀 How to Run

```bash
# Clone the repo
git clone https://github.com/your-username/cs5760-hw1-bpe.git
cd cs5760-hw1-bpe

# Run the script
python bpe_learner.py
```

No external libraries required beyond Python's standard `collections` and `re` modules.

---

## 📤 Sample Output

```
BPE LEARNER - TOY CORPUS
============================================================
Step 1: Most frequent pair: ('e', 'r') — frequency: 9
        New token: er
Step 2: Most frequent pair: ('er', '_') — frequency: 9
        New token: er_
...

WORD SEGMENTATION:
new             -> ['new', '_']
newer           -> ['new', 'er_']
lowest          -> ['low', 'est_']
widest          -> ['w', 'i', 'd', 'est_']
newestest       -> ['new', 'est_', 'est_']
```

---

## 💡 Key Concepts Demonstrated

- **Subword tokenization** — balances vocabulary size vs. coverage
- **OOV handling** — unseen words like `newestest` are broken into known subwords
- **Morpheme alignment** — tokens like `er_` naturally align with English suffixes
- **Greedy merging** — always merges the most frequent pair first (MLE-style)

---

## ⚠️ Limitations

- Uses a **toy corpus** — merge order may differ on larger real-world corpora
- **No smoothing** — pairs with equal frequency are broken arbitrarily by Python's `max()`
- End-of-word marker `_` differs from the `</w>` convention used in some implementations

---

## 📚 Course Information

| Field | Details |
|-------|---------|
| University | University of Central Missouri (UCM) |
| Course | CS5760 — Natural Language Processing |
| Homework | Homework 1, Question 2.2 |

---

