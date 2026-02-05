#🏥 Clinical PDF AI Assistant
An end-to-end **RAG (Retrieval-Augmened Generation)** application designed for medical professionals to query multiple clinical documents simultaneously.

## Key Features
-**Multi-Doc Retrieval**:Searches across 11+ clinical PDFS using a ChromaDB vector store.
-**Deep Context**:Configured with 'k=10' to ensure comprehensive medical context is retrieved.
-**Production Ready**: Fully containerized with Docor for seamless cloud deployment.
-**Interactive UI**: Built with Streamlit for a clean,user-friendly experience.

##Tech Stack
-**LLM**: Groq (Llama-3/Mixtral)
-**Embeddings**: HuggingFace(sentence-transformers)
-**Database**: ChromaDB(Vector Store)
-**Framework**: LangChain & Streamlit
-**Deployment**: Docker & Ngrok

## Local Setup
1.Clone the repository.
2.Add your Groq API Key to the sidebar,\.
3. Run using Docker:
   ```bash
   docker build -t clinical-ai .
   docker run -p 8501:8501 clinical-ai

