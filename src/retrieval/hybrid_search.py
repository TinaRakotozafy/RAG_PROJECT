from src.retrieval.keyword_search import KeywordSearch
from src.retrieval.vector_search import PaymentVectorSearch



def rrf(
    result_lists,
    k=60,
    num_results=5
):

    scores = {}
    docs = {}


    for results in result_lists:

        for rank, doc in enumerate(results):

            key = (
                doc["filename"],
                doc.get("start",0)
            )


            scores[key] = (
                scores.get(key,0)
                +
                1/(k+rank)
            )

            docs[key] = doc


    ranked = sorted(
        scores,
        key=scores.get,
        reverse=True
    )


    return [
        docs[key]
        for key in ranked[:num_results]
    ]



class HybridSearch:


    def __init__(self):

        self.text = KeywordSearch()
        self.vector = PaymentVectorSearch()


    def search(
        self,
        query,
        num_results=5
    ):


        text_results = self.text.search(
            query,
            10
        )


        vector_results = self.vector.search(
            query,
            10
        )


        return rrf(
            [
                text_results,
                vector_results
            ],
            num_results=num_results
        )