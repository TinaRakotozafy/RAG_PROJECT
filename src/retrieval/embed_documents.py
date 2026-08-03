import json
from pathlib import Path
import numpy as np

from embedder import Embedder


CHUNKS_FILE = Path("data/processed/chunks.json")
EMBEDDINGS_FILE = Path("data/processed/embeddings.npy")


def load_chunks():

    with open(
        CHUNKS_FILE,
        "r",
        encoding="utf-8"
    ) as f:
        return json.load(f)


def main():

    print("Loading chunks...")

    chunks = load_chunks()

    print(
        f"{len(chunks)} chunks loaded"
    )

    texts = [
        chunk["content"]
        for chunk in chunks
    ]

    print("Loading embedder...")

    embedder = Embedder()

    print("Generating embeddings...")

    X = embedder.encode_batch(texts)

    print(
        f"Embedding shape: {X.shape}"
    )

    np.save(
        EMBEDDINGS_FILE,
        X
    )

    print(
        f"Saved embeddings to {EMBEDDINGS_FILE}"
    )


if __name__ == "__main__":
    main()