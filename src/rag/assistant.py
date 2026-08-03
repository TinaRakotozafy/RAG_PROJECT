import os
import time
import logfire
from dotenv import load_dotenv
from groq import Groq

from src.retrieval.hybrid_search import HybridSearch
from src.rag.prompt import SYSTEM_PROMPT
from src.config.settings import (
    GROQ_MODEL,
    TEMPERATURE,
    TOP_K
)


load_dotenv()


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


class PaymentOpsAssistant:
    """
    RAG assistant for Digital Payments operations.

    Responsibilities:
    - Retrieve relevant documents
    - Build context
    - Generate answer using LLM
    - Log execution metrics
    """


    def __init__(self):

        self.search_engine = HybridSearch()


    def answer(self, question):

        """
        Generate an answer for a user question.

        Workflow:
        1. Retrieve relevant documents using hybrid search.
        2. Build RAG context.
        3. Generate response with Groq LLM.
        4. Log metrics with Logfire.

        Args:
            question (str):
                User question.

        Returns:
            dict:
                Generated answer,
                retrieved documents,
                latency.
        """

        logfire.info(
            "User question received",
            question=question
        )

        with logfire.span("Hybrid Retrieval"):
            results = self.search_engine.search(
                question,
                num_results=TOP_K
            )

            logfire.info(
                "Documents retrieved",
                question=question,
                documents=[
                    {
                        "filename": doc["filename"],
                        "category": doc.get("category"),
                        "score": doc.get("score")
                    }
                    for doc in results
                ]
            )

        context = ""

        for doc in results:

            context += (
                f"""
            Category:
            {doc.get('category','unknown')}

            Document:
            {doc['filename']}

            Content:
            {doc['content']}

            ---
            """
            )


        prompt = SYSTEM_PROMPT.format(
            context=context,
            question=question
        )

        start_time = time.time()

        try:

            with logfire.span("LLM Generation"):
                response = client.chat.completions.create(

                    model=GROQ_MODEL,

                    messages=[
                        {
                            "role": "system",
                            "content": (
                                "You are an internal Payment Operations expert. "
                                "Answer only from the provided context."
                            )
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],

                    temperature=TEMPERATURE
                )
        except Exception as e:

            logfire.error(
                "LLM generation failed",
                error=str(e)
            )

            return {
                "answer":
                "Unable to generate answer currently.",
                "documents": results,
                "latency": 0
            }

        latency = time.time() - start_time

        logfire.info(
            "Answer generated",
            latency_seconds=latency,
            answer_length=len(response.choices[0].message.content),
            model=GROQ_MODEL
        )

        return {
            "answer": response.choices[0].message.content,
            "documents": results,
            "latency": latency
        }