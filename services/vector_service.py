import os
import chromadb

from dotenv import load_dotenv

load_dotenv()

client = chromadb.PersistentClient(
    path=os.getenv(
        "CHROMA_PERSIST_DIR"
    )
)

collection = client.get_or_create_collection(
    name=os.getenv(
        "CHROMA_COLLECTION_NAME"
    )
)




def store_chunks(
    document_id,
    chunks,
    embeddings
):

    ids = []

    metadatas = []

    for index in range(
        len(chunks)
    ):

        ids.append(
            f"{document_id}_{index}"
        )

        metadatas.append(
            {
                "document_id": str(document_id)
            }
        )

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )



def search_chunks(
    query_embedding,
    top_k=5
):

    results = collection.query(
        query_embeddings=[
            query_embedding
        ],
        n_results=top_k
    )

    return results


def get_collection_count():

    return collection.count()