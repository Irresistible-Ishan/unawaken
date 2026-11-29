from collections import Counter

corpus = {"low": 5, "lower": 2, "lowest": 1}
vocab  = {w: list(w) + ["</w>"] for w in corpus}

def get_pairs(vocab, corpus):
    pairs = Counter()
    for w, f in corpus.items():
        s = vocab[w]
        for a, b in zip(s, s[1:]):
            pairs[(a, b)] += f
    return pairs

print(get_pairs(vocab, corpus))
print(get_pairs(vocab, corpus).most_common(3))
