🏥 Clinical AI Assistant (RAG)
A production-ready RAG (Retrieval-Augmented Generation) application for clinical document intelligence. Built with LangChain, Groq (Llama-3), and ChromaDB, and fully containerized with Docker.

🚀 Cloud Deployment (Fastest Way to Run)
Instead of cloning and building locally, you can pull the fully configured environment (including the 11 medical PDFs and database) directly from Docker Hub
bash:
docker pull shravyakongari/clinical_assistant:v1
docker run -p 8501:8501 shravyakongari/clinical_assistant:v1
🧠 Knowledge Base
This assistant is specialized using 11 clinical sources, including:

WHO Guidelines & India DM Management Protocols

Pharmacological Classifications (KD Tripathi)

Specialized docs for Asthma, Polypharmacy, and Drug Interactions

🛠️ Local Setup
Clone the repository.

Add your Groq API Key to the sidebar.

Run using Docker:

Bash

docker build -t clinical-ai .
docker run -p 8501:8501 clinical-ai
