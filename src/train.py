
import numpy as np
from preprocess import load_corpus, tokenize, build_vocab, angle_map
from circuit import build_model_circuit
from utils import measure_expectation, angle_from_expectation

LR = 0.1
MOM = 0.9

def main():
    lines = load_corpus("data/sample.txt")
    tokens = tokenize(lines)
    vocab, word_to_id = build_vocab(tokens)
    V = len(vocab)

    params = np.random.uniform(0, np.pi, (V, 3))
    velocity = np.zeros_like(params)

    samples = []
    for i in range(len(tokens)-3):
        ctx = tokens[i:i+3]
        target = tokens[i+3]
        samples.append((ctx, target))

    for epoch in range(10):
        total_loss = 0
        for ctx, tgt in samples:
            angles = np.vstack([params[word_to_id[w]] for w in ctx])
            circuit = build_model_circuit(angles)
            exp = measure_expectation(circuit)
            pred_angle = angle_from_expectation(exp)

            target_angle = params[word_to_id[tgt]][1]
            loss = (pred_angle - target_angle)**2
            total_loss += loss

            grad = 2*(pred_angle - target_angle)

            for w in ctx:
                velocity[word_to_id[w]] = MOM*velocity[word_to_id[w]] - LR*grad
                params[word_to_id[w]] += velocity[word_to_id[w]]

        print(f"epoch {epoch}, loss={total_loss:.4f}")

if __name__ == "__main__":
    main()
