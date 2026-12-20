from pathlib import Path
from pdf_processor import process_pdf

project_dir = Path(__file__).resolve().parent.parent
pdf_path = project_dir / "data" / "sample.pdf"

print("PDF path:", pdf_path)
print("PDF exists:", pdf_path.exists())

if pdf_path.exists():
    chunks = process_pdf(str(pdf_path))

    print("\nFirst Chunk:")
    if chunks:
        print(chunks[0]["text"][:300])
    else:
        print("No text extracted.")
else:
    print("ERROR: PDF not found!")
