from pathlib import Path


BASE_DIR = Path(
    "data/knowledge_base"
)


def read_documents():

    documents = []

    for file in BASE_DIR.rglob("*.md"):

        content = file.read_text(
            encoding="utf-8"
        )


        documents.append(
            {
                "filename": file.name,
                "category": file.parent.name,
                "content": content,
                "path": str(file)
            }
        )


    return documents



if __name__ == "__main__":

    docs = read_documents()

    print(
        f"Number of documents: {len(docs)}"
    )

    print(docs[0])