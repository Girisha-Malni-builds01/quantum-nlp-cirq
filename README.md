# Quantum NLP with Cirq – Minimal Implementation

This repository contains a clean, debt‑free, and fully reproducible implementation of a rotation‑based Quantum NLP experiment using Cirq. The goal is clarity and correctness, not performance or innovation.

## Features
- 3‑axis word embeddings mapped to quantum rotations  
- 4‑qubit circuit: 3 input qubits + 1 measurement qubit  
- Deterministic preprocessing and vocabulary indexing  
- Parameter‑shift gradients  
- Gradient descent with momentum  

## Project Structure
```
quantum_nlp_project/
│
├── src/
│   ├── preprocess.py
│   ├── circuit.py
│   ├── train.py
│   └── utils.py
│
├── data/
│   └── sample.txt
│
└── README.md
```

## Requirements
- Python 3.10+
- cirq>=1.3
- numpy

Install dependencies:
```
pip install -r requirements.txt
```

## Running Training
```
python src/train.py
```

## Ablation Summary
| Configuration | Parameter Count | Notes |
|--------------|------------------|-------|
| 3‑axis embedding (Rx,Ry,Rz) | 3 per word | More stable |
| 1‑axis embedding (Rx only) | 1 per word | Less stable |

## Citation
If used in academic contexts, cite your paper.

## Code Philosophy
- No unnecessary abstractions
- No experimental features
- Fully reproducible
- Simple enough for readers, correct enough for reviewers
