import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

if __package__:
    from .embedding import model
    from .vector_store import search_embeddings
else:
    from embedding import model
    from vector_store import search_embeddings

project_dir = Path(__file__).resolve().parent.parent
load_dotenv(project_dir / ".env", override=True)

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def answer_question(question, pdf_collection=None):

    query_embedding = model.encode(question)

    if pdf_collection is None:
        results = search_embeddings(
            query_embedding, top_k=3
        )
    else:
        results = pdf_collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=min(3, pdf_collection.count())
        )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    if not documents:
        return "No relevant documents found."

    context = "\n\n".join(documents)

    prompt = f"""
    Answer the question using only the context below.
    If the answer is not in the context, say so.

    Context:
    {context}

    Question:
    {question}
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    pages = sorted({
        m["page_number"] for m in metadatas
    })

    return f"{response.text}\n\nSource pages: {pages}"


if __name__ == "__main__":

    question = input("Enter your question: ")
    print(answer_question(question))