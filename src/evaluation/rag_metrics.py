import logfire


def keyword_match_score(answer, expected):

    answer = answer.lower()
    expected = expected.lower()

    keywords = expected.split()

    matches = 0

    for word in keywords:
        if word in answer:
            matches += 1

    return matches / len(keywords)



def evaluate_answer(
        question,
        answer,
        expected
):

    score = keyword_match_score(
        answer,
        expected
    )


    logfire.info(
        "RAG evaluation",
        question=question,
        score=score
    )


    return score