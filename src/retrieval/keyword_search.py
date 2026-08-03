import json
from minsearch import Index


CHUNKS_FILE = "data/processed/chunks.json"


class KeywordSearch:

    def __init__(self):

        with open(
            CHUNKS_FILE,
            "r",
            encoding="utf-8"
        ) as f:
            self.chunks = json.load(f)


        self.index = Index(
            text_fields=[
                "content"
            ],
            keyword_fields=[
                "filename",
                "category"
            ]
        )

        self.index.fit(
            self.chunks
        )


    def search(
        self,
        query,
        num_results=5
    ):

        return self.index.search(
            query,
            num_results=num_results
        )