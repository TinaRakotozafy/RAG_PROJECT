import json
import pandas as pd


with open("data/evaluation/rag_results.json") as f:
    results = json.load(f)


df = pd.DataFrame(results)

print("\n========== SUMMARY ==========")

print(f"Questions : {len(df)}")
print(f"Average score : {df.score.mean():.2f}")
print(f"Best score : {df.score.max():.2f}")
print(f"Worst score : {df.score.min():.2f}")


print("\n========== BEST ANSWERS ==========")

print(
    df.sort_values(
        "score",
        ascending=False
    )[["question", "score"]]
)


print("\n========== LOWEST SCORES ==========")

print(
    df.sort_values(
        "score"
    )[["question", "score"]]
)