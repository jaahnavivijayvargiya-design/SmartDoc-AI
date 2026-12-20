from pdf_processor import process_pdf
from embedding import generate_embeddings
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent
pdf_path = project_dir / "data" / "sample.pdf"

chunks = process_pdf(str(pdf_path))

embeddings = generate_embeddings(chunks)

print("Total chunks:", len(chunks))
print("Embedding shape:", embeddings.shape)
print("First embedding:", embeddings[0][:5])