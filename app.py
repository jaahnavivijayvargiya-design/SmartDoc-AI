import streamlit as st

from src.pdf_processor import process_pdf


# Page configuration

st.set_page_config(
    page_title="SmartDoc AI",
    page_icon="📚",
    layout="wide"
)


# Application title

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


# Process PDF

if uploaded_file is not None:

    st.success(
        f"Successfully uploaded: {uploaded_file.name}"
    )

    if st.button("Process PDF"):

        try:

            with st.spinner("Processing your PDF..."):

                chunks = process_pdf(uploaded_file)

            st.success("PDF processed successfully!")

            st.write("Total chunks:", len(chunks))

            st.subheader("Extracted PDF Content")

            for i, chunk in enumerate(chunks):

                with st.expander(f"Chunk {i + 1}"):

                    st.write("Page:", chunk["page"])

                    st.write(chunk["text"])

            st.session_state["chunks"] = chunks

        except Exception as e:

            st.error(f"Error processing PDF: {e}")

else:

    st.info("Please upload a PDF to get started.")


st.divider()

st.caption("SmartDoc AI | Built with Python and Streamlit")