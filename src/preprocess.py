
import numpy as np

def load_corpus(path):
    with open(path, "r") as f:
        lines = [l.strip().lower() for l in f if l.strip()]
    return lines

def tokenize(lines):
    tokens = []
    for l in lines:
        l = l.replace(".", "").replace(",", "")
        tokens.extend(l.split())
    return tokens

def build_vocab(tokens):
    vocab = sorted(set(tokens))
    word_to_id = {w: i for i, w in enumerate(vocab)}
    return vocab, word_to_id

def angle_map(idx, vocab_size):
    base = np.pi * (idx / vocab_size)
    return np.array([base,
                     (base + np.pi/3) % np.pi,
                     (base + 2*np.pi/3) % np.pi])
