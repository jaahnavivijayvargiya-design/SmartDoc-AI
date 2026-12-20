from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(chunks):
    """
    Convert text chunks into numerical embeddings.
    """

    if not chunks:
        raise ValueError("No chunks provided!")

    texts = [chunk["text"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        show_progress_bar=True
    )

    print("Embeddings generated successfully!")
    print("Total embeddings:", len(embeddings))
    print("Embedding dimension:", embeddings.shape[1])

    return embeddings