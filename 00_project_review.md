SmartDoc AI – RAG-Based Document Question Answering System

1. Project Overview

SmartDoc AI is an AI-powered document question-answering application that allows users to upload PDF documents and ask questions based on their content.

The system uses Retrieval-Augmented Generation (RAG) to retrieve relevant information from uploaded documents and generate accurate, context-based answers using a Large Language Model (LLM).

2. Problem Statement

Reading and searching through lengthy PDF documents manually is time-consuming.

Users often struggle to find specific information from academic notes, research papers, reports and other documents.

SmartDoc AI aims to solve this problem by providing an intelligent document assistant that retrieves relevant information and answers user questions quickly.

3. Project Objectives

* Allow users to upload PDF documents.
* Extract text from uploaded documents.
* Divide text into smaller chunks.
* Convert chunks into numerical embeddings.
* Store embeddings in a vector database.
* Retrieve relevant information using semantic search.
* Generate answers using an LLM.
* Display source documents and page references.
* Evaluate the accuracy and relevance of generated answers.

4. Technology Stack

* Programming Language: Python
* Frontend: Streamlit
* LLM: Llama 3.2 through Ollama
* Embedding Model: Sentence Transformers
* Vector Database: ChromaDB
* PDF Processing: PyPDF
* Development Environment: VS Code
* Version Control: Git and GitHub

5. RAG Architecture

The application will follow these steps:

1. User uploads a PDF document.
2. PDF text is extracted.
3. Extracted text is divided into smaller chunks.
4. Embeddings are generated for each chunk.
5. Embeddings are stored in ChromaDB.
6. User enters a question.
7. The question is converted into an embedding.
8. Relevant chunks are retrieved using semantic search.
9. Retrieved information is passed to the LLM.
10. The LLM generates an answer using the retrieved context.
11. The application displays the answer with source references.

6. Core Features

* PDF document upload.
* Multiple document support.
* Semantic search.
* AI-powered question answering.
* Source citations and page references.
* Chat history.
* Document summarization.
* Reranking of retrieved chunks.
* Evaluation dashboard.

7. Advanced Features

* Cross-encoder reranking.
* Retrieval accuracy evaluation.
* Answer quality evaluation.
* Comparison of retrieval with and without reranking.
* Support for scanned PDFs through OCR.

8. Expected Outcome

A functional AI-powered document assistant that can understand uploaded documents, retrieve relevant information and generate context-aware answers with supporting source references.

9. Future Improvements

* Support for additional document formats.
* Improved retrieval techniques.
* Better evaluation metrics.
* Cloud deployment.
* Improved user interface.

10. Development Goal

The goal is to build a complete, practical RAG application while understanding every component, from PDF processing and embeddings to vector search and LLM integration.