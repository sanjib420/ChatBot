import os

from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv

load_dotenv()

MODEL_NAME = os.getenv(
    "EMBEDDING_MODEL_NAME",
    "sentence-transformers/all-MiniLM-L6-v2"
)

model = SentenceTransformer(
    MODEL_NAME
)


def generate_embedding(text):

    embedding = model.encode(
        text,
        convert_to_numpy=True
    )

    return embedding.tolist()