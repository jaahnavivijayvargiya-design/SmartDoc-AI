import chromadb

client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = client.get_or_create_collection(
    name="smartdoc_collection"
)


def store_embeddings(chunks, embeddings, page_numbers=None):

    ids = [f"chunk_{i}" for i in range(len(chunks))]

    documents = [chunk["text"] for chunk in chunks]

    metadatas = []

    for i in range(len(chunks)):
        page = page_numbers[i] if page_numbers else chunks[i]["page"]

        metadatas.append({
            "chunk_id": i,
            "page_number": page
        })

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )

    print("\nEmbeddings stored successfully!")
    print("Total stored:", len(chunks))
    print("Database count:", collection.count())


def search_embeddings(query_embedding, top_k=3):

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=min(top_k, collection.count())
    )

    return results