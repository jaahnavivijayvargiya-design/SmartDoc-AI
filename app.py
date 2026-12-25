import streamlit as st
import chromadb
import hashlib
import uuid

from src.pdf_processor import process_pdf
from src.embedding import generate_embeddings
from src.rag import answer_question


# Page Configuration

st.set_page_config(
    page_title="SmartDoc AI",
    page_icon="📚",
    layout="wide"
)


# Session State

if "chunks" not in st.session_state:
    st.session_state["chunks"] = []

if "pdf_collection" not in st.session_state:
    st.session_state["pdf_collection"] = None

if "file_hash" not in st.session_state:
    st.session_state["file_hash"] = None

if "answer" not in st.session_state:
    st.session_state["answer"] = None

if "pdf_client" not in st.session_state:
    st.session_state["pdf_client"] = chromadb.EphemeralClient()


# Application Title

st.title("📚 SmartDoc AI")

st.subheader("Your AI Document Assistant")

st.write(
    "Upload your PDF documents and ask questions "
    "about their content."
)

st.divider()


# PDF Upload

uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

current_hash = (
    hashlib.sha256(uploaded_file.getvalue()).hexdigest()
    if uploaded_file is not None else None
)


# Reset When a Different PDF Is Uploaded

if current_hash != st.session_state["file_hash"]:

    old_collection = st.session_state["pdf_collection"]

    if old_collection is not None:
        st.session_state["pdf_client"].delete_collection(
            name=old_collection.name
        )

    st.session_state["chunks"] = []
    st.session_state["pdf_collection"] = None
    st.session_state["answer"] = None
    st.session_state["file_hash"] = current_hash


# PDF Processing

if uploaded_file is not None:

    st.success(
        f"Successfully uploaded: {uploaded_file.name}"
    )

    if st.button(
        "Process PDF",
        disabled=st.session_state["pdf_collection"] is not None
    ):

        try:

            with st.spinner("Processing your PDF..."):

                uploaded_file.seek(0)

                chunks = process_pdf(uploaded_file)

                if not chunks:
                    raise ValueError("No text found in the PDF.")

                embeddings = generate_embeddings(chunks)

                collection = (
                    st.session_state["pdf_client"]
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

                st.session_state["chunks"] = chunks

                st.session_state["pdf_collection"] = collection

        except Exception as e:

            st.error(f"Error processing PDF: {e}")

else:

    st.info("Please upload a PDF to get started.")


# Question Answering

if st.session_state["pdf_collection"] is not None:

    st.success("PDF processed successfully!")

    st.metric(
        "Total Chunks",
        len(st.session_state["chunks"])
    )

    st.divider()

    st.subheader("💬 Ask Your Document")

    with st.form("question_form"):

        question = st.text_input(
            "Enter your question",
            placeholder="What is this document about?"
        )

        ask = st.form_submit_button(
            "Ask AI",
            type="primary"
        )

    if ask:

        if question.strip():

            try:

                with st.spinner("Generating your answer..."):

                    st.session_state["answer"] = answer_question(
                        question,
                        st.session_state["pdf_collection"]
                    )

            except Exception as e:

                st.session_state["answer"] = None
                st.error(f"Error generating answer: {e}")

        else:

            st.warning("Please enter a question.")


    # Display AI Answer

    if st.session_state["answer"]:

        st.subheader("🤖 AI Response")

        st.markdown(st.session_state["answer"])


    # Extracted PDF Content

    st.divider()

    with st.expander("📄 View Extracted PDF Content"):

        for i, chunk in enumerate(
            st.session_state["chunks"]
        ):

            st.markdown(f"**Chunk {i + 1}**")

            st.write("Page:", chunk["page"])

            st.write(chunk["text"])

            st.divider()


# Footer

st.divider()

st.caption("SmartDoc AI | Built with Python and Streamlit")