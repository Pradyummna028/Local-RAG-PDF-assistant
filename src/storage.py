import pickle
import os

def save_chunks(chunks, path="chunks.pkl"):
    with open(path, "wb") as f:
        pickle.dump(chunks, f)


def load_chunks(path="chunks.pkl"):
    if os.path.exists(path):
        with open(path, "rb") as f:
            return pickle.load(f)
    return None