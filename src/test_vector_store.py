from pathlib import Path

from pdf_processor import process_pdf
from embedding import generate_embeddings
from vector_store import store_embeddings, search_embeddings

# Locate the PDF
project_dir = Path(__file__).resolve().parent.parent
pdf_path = project_dir / "data" / "sample.pdf"

# Step 1: Process PDF
chunks = process_pdf(str(pdf_path))

# Step 2: Generate embeddings
embeddings = generate_embeddings(chunks)

# Step 3: Extract page numbers
page_numbers = [chunk["page"] for chunk in chunks]

# Step 4: Store in ChromaDB
store_embeddings(chunks, embeddings, page_numbers)

# Step 5: Search the PDF
question = "What is the main topic of this document?"

query_embedding = generate_embeddings([
    {"text": question}
])[0]

results = search_embeddings(query_embedding, top_k=3)

# Step 6: Display results
print("\n========== SEARCH RESULTS ==========")

for i, document in enumerate(results["documents"][0], start=1):
    page = results["metadatas"][0][i - 1]["page_number"]

    print(f"\nResult {i}")
    print(f"Page: {page}")
    print(f"Content:\n{document[:500]}")
    print("-----------------------------------")