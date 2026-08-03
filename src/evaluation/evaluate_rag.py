import json

from src.rag.assistant import PaymentOpsAssistant


assistant = PaymentOpsAssistant()


with open(
    "data/evaluation/questions.json"
) as f:
    questions = json.load(f)



def keyword_score(answer, keywords):

    answer = answer.lower()

    matches = 0

    for keyword in keywords:

        if keyword.lower() in answer:
            matches += 1

    return matches / len(keywords)


results = []
scores = []


for q in questions:

    result = assistant.answer(
        q["question"]
    )

    answer = result["answer"]

    score = keyword_score(
        answer,
        q["expected_keywords"]
    )

    results.append({
        "question": q["question"],
        "score": score,
        "answer": answer,
        "sources": [
            doc["filename"]
            for doc in result["documents"]
        ]
    })

    print("-----------------------")
    print("Question:")
    print(q["question"])

    print("\nScore:")
    print(score)

    print("\nAnswer:")
    print(answer)

    print("\nSources:")

    for doc in result["documents"]:
        print("-", doc["filename"])


    scores.append(score)



average = sum(scores) / len(scores)


print("=======================")
print(
    f"Average RAG score: {average:.2f}"
)
with open(
    "data/evaluation/rag_results.json",
    "w"
) as f:
    json.dump(
        results,
        f,
        indent=4
    )

print("\nResults saved to data/evaluation/rag_results.json")