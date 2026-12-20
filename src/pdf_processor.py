from pypdf import PdfReader


def extract_text_from_pdf(pdf_path):
    """
    Extract text from every page of a PDF.
    """

    reader = PdfReader(pdf_path)

    extracted_pages = []

    for page_number, page in enumerate(reader.pages, start=1):

        text = page.extract_text()

        if text:
            extracted_pages.append({
                "page": page_number,
                "text": text
            })

    return extracted_pages


def split_text_into_chunks(pages, chunk_size=1000, overlap=150):
    """
    Divide extracted PDF text into smaller chunks.
    """

    chunks = []

    for page in pages:

        text = page["text"]

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk = text[start:end]

            if chunk.strip():
                chunks.append({
                    "page": page["page"],
                    "text": chunk
                })

            start += chunk_size - overlap

    return chunks


def process_pdf(pdf_path):

    pages = extract_text_from_pdf(pdf_path)

    chunks = split_text_into_chunks(pages)

    print("PDF processing completed!")
    print("Total pages:", len(pages))
    print("Total chunks:", len(chunks))

    return chunks