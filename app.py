import streamlit as st
import chromadb
import hashlib
import uuid

from src.pdf_processor import process_pdf
from src.embedding import generate_embeddings
from src.rag import answer_question, summarize_document


# Page Configuration

st.set_page_config(
    page_title="SmartDoc AI",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)


# Session State

defaults = {
    "chunks": [],
    "pdf_collection": None,
    "file_hash": None,
    "messages": []
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

if "pdf_client" not in st.session_state:
    st.session_state.pdf_client = chromadb.EphemeralClient()


# Sidebar

with st.sidebar:


    st.title("📚 SmartDoc AI")

    st.caption("Intelligent Document Assistant")

    st.divider()

    st.subheader("Document Workspace")

    uploaded_file = st.file_uploader(
        "Upload a PDF document",
        type=["pdf"]
    )

    current_hash = (
        hashlib.sha256(
            uploaded_file.getvalue()
        ).hexdigest()
        if uploaded_file is not None
        else None
    )


    # Reset when the document changes

    if current_hash != st.session_state.file_hash:

        old_collection = st.session_state.pdf_collection

        if old_collection is not None:
            st.session_state.pdf_client.delete_collection(
                name=old_collection.name
            )

        st.session_state.chunks = []
        st.session_state.pdf_collection = None
        st.session_state.messages = []
        st.session_state.file_hash = current_hash


    # Process PDF

    if uploaded_file is not None:

        st.write(f"📄 {uploaded_file.name}")

        if st.button(
            "Process Document",
            type="primary",
            use_container_width=True,
            disabled=st.session_state.pdf_collection is not None
        ):

            try:

                with st.spinner("Analysing your document..."):

                    uploaded_file.seek(0)

                    chunks = process_pdf(uploaded_file)

                    if not chunks:
                        raise ValueError(
                            "No text found in the PDF."
                        )

                    embeddings = generate_embeddings(chunks)

                    collection = (
                        st.session_state.pdf_client
                        .create_collection(
                            name=f"pdf_{uuid.uuid4().hex}"
                        )
                    )

                    collection.upsert(
                        ids=[
                            f"chunk_{i}"
                            for i in range(len(chunks))
                        ],
                        documents=[
                            chunk["text"]
                            for chunk in chunks
                        ],
                        embeddings=embeddings.tolist(),
                        metadatas=[
                            {"page_number": chunk["page"]}
                            for chunk in chunks
                        ]
                    )

                    st.session_state.chunks = chunks
                    st.session_state.pdf_collection = collection

            except Exception as e:

                st.error(f"Processing error: {e}")


    # Document Statistics

    if st.session_state.pdf_collection is not None:

        st.success("Document ready")

        st.divider()

        st.subheader("Document Statistics")

        st.metric(
            "Text Chunks",
            len(st.session_state.chunks)
        )

        st.metric(
            "Pages with Extracted Text",
            len({
                chunk["page"]
                for chunk in st.session_state.chunks
            })
        )

        st.divider()

        if st.button(
            "📝 Summarise Document",
            use_container_width=True
        ):
            try:
                with st.spinner("Summarising your document..."):
                    summary = summarize_document(
                        st.session_state.chunks
                    )

                st.session_state.messages.append({
                    "role": "user",
                    "content": "Summarise this document."
                })

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": summary
                })

            except Exception as e:
                st.error(f"Summarisation error: {e}")

        if st.button(
            "🗑️ Clear Chat",
            use_container_width=True
        ):
            st.session_state.messages = []
            st.rerun()


    st.divider()

    st.caption("SmartDoc AI v2.0")
    st.caption("Powered by Gemini and RAG")


# Main Application

st.title("SmartDoc AI")

st.caption(
    "Upload. Understand. Ask. Discover."
)

st.divider()


# Welcome Screen

if st.session_state.pdf_collection is None:

    st.header("Welcome to SmartDoc AI")

    st.write(
        "Your intelligent assistant for understanding "
        "and exploring PDF documents."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 📄 Upload")
        st.write("Upload and process your PDF documents.")

    with col2:
        st.markdown("### 💬 Ask")
        st.write("Ask questions about your documents.")

    with col3:
        st.markdown("### 🔍 Explore")
        st.write("Get AI-powered answers with source references.")

    st.info(
        "Upload and process a PDF from the sidebar to begin."
    )


# Chat Interface

else:

    st.subheader("Document Conversation")

    # Display previous messages

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])


    # User input

    question = st.chat_input(
        "Ask anything about your document..."
    )

    if question and question.strip():

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.markdown(question)


        # AI Response

        with st.chat_message("assistant"):

            try:

                with st.spinner("Thinking..."):

                    response = answer_question(
                        question,
                        st.session_state.pdf_collection
                    )

                st.markdown(response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:

                st.error(f"Error generating response: {e}")