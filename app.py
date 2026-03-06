import streamlit as st
import numpy as np
import os

from src.pdf_loader import load_pdf
from src.ocr_loader import extract_text_from_scanned_pdf
from src.chunking import chunk_text
from src.embeddings import get_embeddings
from src.vector_store import create_faiss_index, save_index, load_index
from src.retriever import retrieve
from src.llm import generate_answer
from src.storage import save_chunks, load_chunks


INDEX_PATH = "faiss.index"
CHUNKS_PATH = "chunks.pkl"


st.title("Local RAG PDF Assistant")

st.write("Upload a PDF and ask questions about it.")


uploaded_file = st.file_uploader("Upload a PDF", type="pdf")


if uploaded_file:

    pdf_path = "temp.pdf"

    with open(pdf_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    if st.button("Process Document"):

        with st.spinner("Processing PDF..."):

            text = load_pdf(pdf_path)
            if len(text.strip()) < 100:
                text = extract_text_from_scanned_pdf(pdf_path)
            chunks = chunk_text(text)

            embeddings = get_embeddings(chunks)

            index = create_faiss_index(embeddings)

            save_index(index, INDEX_PATH)
            save_chunks(chunks, CHUNKS_PATH)

        st.success("Document processed!")


question = st.text_input("Ask a question")


if question:

    index = load_index(INDEX_PATH)
    chunks = load_chunks(CHUNKS_PATH)

    query_embedding = get_embeddings([question])

    retrieved_chunks = retrieve(query_embedding, index, chunks)

    context = "\n".join(retrieved_chunks)

    answer = generate_answer(context, question)

    st.subheader("Answer")

    answer_box = st.empty()
    full_answer = ""

    for token in generate_answer(context, question):
        full_answer += token
        answer_box.write(full_answer)

    st.subheader("Sources")

    for i, chunk in enumerate(retrieved_chunks):
        st.markdown(f"**Source {i+1}:**")
        st.write(chunk)
        st.write("---")
