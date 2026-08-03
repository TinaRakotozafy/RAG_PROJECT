import json
from tqdm import tqdm

from retrieval.keyword_search import KeywordSearch
from retrieval.vector_search import PaymentVectorSearch
from retrieval.hybrid_search import HybridSearch



QUESTIONS_FILE = "data/evaluation/questions.json"



def load_questions():

    with open(
        QUESTIONS_FILE,
        "r",
        encoding="utf-8"
    ) as f:
        return json.load(f)



def compute_relevance(
    question,
    search_function
):

    results = search_function(
        question["question"]
    )

    relevance = []

    for doc in results:

        relevance.append(
            int(
                question["expected_file"]
                in doc["filename"]
            )
        )

    return relevance



def hit_rate(results):

    hits = 0

    for line in results:

        if 1 in line:
            hits += 1

    return hits / len(results)



def mrr(results):

    score = 0

    for line in results:

        for rank, value in enumerate(line):

            if value == 1:

                score += 1 / (rank + 1)
                break

    return score / len(results)



def evaluate(
    questions,
    search_function
):

    relevance = []

    for q in tqdm(questions):

        relevance.append(
            compute_relevance(
                q,
                search_function
            )
        )


    return {
        "hit_rate": hit_rate(relevance),
        "mrr": mrr(relevance)
    }



if __name__ == "__main__":


    questions = load_questions()


    keyword = KeywordSearch()
    vector = PaymentVectorSearch()
    hybrid = HybridSearch()


    results = {

        "keyword": evaluate(
            questions,
            keyword.search
        ),

        "vector": evaluate(
            questions,
            vector.search
        ),

        "hybrid": evaluate(
            questions,
            hybrid.search
        )

    }


    print(json.dumps(
        results,
        indent=4
    ))