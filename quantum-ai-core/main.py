from quantum_math import quantum_flip
from tokenizer import tokenize
import json

if __name__ == "__main__":
    print("Quantum-AI-Core initialized!")

    print("Quantum flip result:", quantum_flip())

    print("Tokenized:", tokenize("Hello Quantum AI"))

    cfg = json.load(open("config.json"))
    print("Config loaded:", cfg)
