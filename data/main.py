from ingestion.embed_store import create_vector_store
from retrieval.query_engine import retrieve_context, generate_answer


def run_rag():
    print("Building vector database")
    collection = create_vector_store()

    while True:
        query = input("\nAsk a question (or type exit): ")
        if query.lower() == "exit":
            break
        docs, metadata = retrieve_context(query, collection)
        answer = generate_answer(query, docs)
        print("\nAnswer:\n")
        print(answer)

        print("\nSources:")
        for m in metadata:
            print("-", m["section"])

if __name__ == "__main__":
    run_rag()