from sentence_transformers import SentenceTransformer
import chromadb
from ingestion.chunk_docs import prepare_chunks


def create_vector_store():

    chunks = prepare_chunks()

    model = SentenceTransformer("all-MiniLM-L6-v2")
    client = chromadb.Client()
    collection = client.create_collection(name="wyrd_wiki")

    for i, chunk in enumerate(chunks):

        embedding = model.encode(chunk["text"]).tolist()

        collection.add(
            documents=[chunk["text"]],
            embeddings=[embedding],
            metadatas=[{
                "section": chunk["section"]
            }],
            ids=[str(i)]
        )

    print("Vector DB created with", len(chunks), "chunks")

    return collection


if __name__ == "__main__":
    create_vector_store()