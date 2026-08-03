from read_documents import read_documents
import json
from pathlib import Path

def chunk_documents(
        documents,
        size=2000,
        step=1000
):

    chunks = []


    for doc in documents:

        content = doc["content"]

        for start in range(
            0,
            len(content),
            step
        ):

            chunk = content[
                start:start+size
            ]


            chunks.append(
                {
                    "filename": doc["filename"],
                    "category": doc["category"],
                    "content": chunk,
                    "chunk_id": len(chunks)
                }
            )


    return chunks



if __name__ == "__main__":

    documents = read_documents()

    chunks = chunk_documents(
        documents
    )


    print(
        f"Documents: {len(documents)}"
    )

    print(
    f"Chunks: {len(chunks)}"
    )

    Path("data/processed").mkdir(
        parents=True,
        exist_ok=True
    )

    with open(
        "data/processed/chunks.json",
        "w",
        encoding="utf-8"
    ) as f:
        json.dump(
            chunks,
            f,
            indent=2,
            ensure_ascii=False
        )

    print("Saved chunks.json")