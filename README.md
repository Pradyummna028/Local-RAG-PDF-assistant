# RAG PDF Intelligence

Local AI system that allows users to ask questions from PDFs using Retrieval Augmented Generation (RAG).

• Built a PDF Question Answering system using vector search and local LLM inference via Ollama
• Implemented document chunking, embedding generation, and semantic retrieval.
• Developed interactive UI using Streamlit with ~1 second response time

## Tech Stack

- Ollama phi3:mini
- Faiss
- Streamlit
- SentenceTransformer

## Features

- Upload PDF
- Ask questions
- AI answers from document
- Runs fully locally
- Fast response (~1 second)


## Installation

git clone 

pip install -r requirements.txt

ollama run phi3:mini

streamlit run app.py
