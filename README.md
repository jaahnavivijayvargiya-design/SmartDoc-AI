# SmartDoc AI v2.0

An intelligent AI-powered document assistant that enables users to upload PDF documents, ask natural language questions, and receive context-based answers using Retrieval-Augmented Generation (RAG).

## Live Demo

[Launch SmartDoc AI](https://smartdoc-ai-jaahnavi.streamlit.app)

## Overview

SmartDoc AI simplifies the process of understanding lengthy PDF documents by combining semantic search with generative AI. It retrieves relevant document content and uses Google Gemini to generate context-aware responses.

## Key Features

- PDF document uploading and processing
- Text extraction and document chunking
- Semantic embedding generation
- Retrieval-Augmented Generation (RAG)
- Gemini-powered question answering
- Document summarization
- Source page references
- Interactive chat history
- Clear Chat functionality
- Streamlit-based user interface
- Cloud deployment

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| PyPDF | PDF text extraction |
| Sentence Transformers | Semantic embeddings |
| ChromaDB | Vector database |
| Google Gemini | AI response generation |
| NumPy | Numerical computation |
| Python-dotenv | Environment variable management |
| Git & GitHub | Version control |
| Streamlit Community Cloud | Deployment |

## System Architecture

```mermaid
flowchart TD
    A[PDF Upload] --> B[Text Extraction]
    B --> C[Document Chunking]
    C --> D[Embedding Generation]
    D --> E[Vector Store]
    F[User Question] --> G[Semantic Retrieval]
    E --> G
    G --> H[Google Gemini]
    H --> I[Context-Based Answer]
    I --> J[Source Page References]
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/jaahnavivijayvargiya-design/SmartDoc-AI.git
cd SmartDoc-AI
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Never commit your API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```
## Application Screenshots

### Home Interface

![Home Interface](screenshots/homepage.png)

### PDF Processing

![PDF Processing](screenshots/pdf-processing.png)

### RAG-Based Question Answering

![RAG Response](screenshots/rag-response.png)
## Use Cases

- Academic research
- Study material summarization
- Document exploration
- Educational assistance
- Information retrieval

## Limitations

- Answer quality depends on document text extraction and retrieval accuracy.
- Scanned PDFs may require OCR.
- AI-generated responses should be verified against the original document.
- API usage and cloud resource limits may affect availability.
- Use non-sensitive documents in the public demo.

## Future Enhancements

- Multi-document question answering
- OCR support for scanned PDFs
- Advanced retrieval and reranking
- Chat history export
- User authentication
- Multilingual document support
- Automated RAG evaluation

## Developer

**Jaahnavi Vijayvargiya**

[GitHub Profile](https://github.com/jaahnavivijayvargiya-design)