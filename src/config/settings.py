import os
from dotenv import load_dotenv

load_dotenv()


GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "llama-3.3-70b-versatile"
)


TEMPERATURE = float(
    os.getenv(
        "TEMPERATURE",
        "0.2"
    )
)


TOP_K = int(
    os.getenv(
        "TOP_K",
        "5"
    )
)