import chromadb
from transformers import pipeline


# Question Model
qa_model = pipeline(
    "question-answering",
    model="deepset/roberta-base-squad2"
)


def get_collection():
    client = chromadb.Client()
    collection = client.get_or_create_collection(name="wyrd_wiki")
    return collection


def retrieve_context(query, collection):

    results = collection.query(
        query_texts=[query],
        n_results=4
    )

    docs = results["documents"][0]
    metadata = results["metadatas"][0]

    context = " ".join(docs)

    return context, metadata


def generate_answer(query, context):

    sentences = context.split(". ")
    answer = ". ".join(sentences[:3]).strip()

    return answer