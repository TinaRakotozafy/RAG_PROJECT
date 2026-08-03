import json
import numpy as np

from minsearch import VectorSearch

from src.retrieval.embedder import Embedder


CHUNKS_FILE = "data/processed/chunks.json"
EMBEDDINGS_FILE = "data/processed/embeddings.npy"


class PaymentVectorSearch:


    def __init__(self):

        with open(
            CHUNKS_FILE,
            "r",
            encoding="utf-8"
        ) as f:
            self.chunks = json.load(f)


        self.X = np.load(
            EMBEDDINGS_FILE
        )


        self.embedder = Embedder()


        self.index = VectorSearch(
            keyword_fields=[
                "filename",
                "category"
            ]
        )


        self.index.fit(
            self.X,
            self.chunks
        )


    def search(
        self,
        query,
        num_results=5
    ):

        query_vector = self.embedder.encode(
            query
        )

        results = self.index.search(
            query_vector
        )

        return results[:num_results]