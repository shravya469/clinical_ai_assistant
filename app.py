import streamlit as st
import os
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

# 1. INITIAL PAGE SETUP
st.set_page_config(page_title="Clinical Assistant", page_icon="🩺", layout="wide")

# --- 2.Loading the DB---
@st.cache_resource
def get_vector_db():
    # We use the same embedding model you used to create the DB
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    # Point to the folder you just created
    return Chroma(persist_directory="./clinical_db", embedding_function=embeddings)

vector_db = get_vector_db()

#  3. SIDEBAR CONFIGURATION
with st.sidebar:
    st.header("⚙️ App Settings")
    api_key = st.text_input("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:", type="password")
    model_choice = st.selectbox("Select Model:", ["llama-3.3-70b-versatile", "llama-3.1-8b-instant"])
    st.divider()
    st.info("System is searching 11 Clinical PDFs using Deep Retrieval (k=10).")

#  4. CHAT HISTORY LOGIC 
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 5. THE SEARCH & ANSWER LOGIC 
if prompt := st.chat_input("Ask a medical question..."):
    if not api_key:
        st.warning("Please enter your Groq API Key in the sidebar.")
    else:
        # Add user message to history
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.spinner("Searching documents and thinking..."):
            # A. Retrieve
            docs = vector_db.similarity_search(prompt, k=10)
            context_text = ""
            for d in docs:
                context_text += f"\nSOURCE: {d.metadata.get('source')} (PG {d.metadata.get('page')})\n{d.page_content}\n---\n"

            # B. Generate
            llm = ChatGroq(model_name=model_choice, groq_api_key=api_key, temperature=0)
            
            system_msg = """You are a precise Clinical Decision Support Assistant.
            - Use ONLY the provided context.
            - If the info is missing, say so clearly.
            - Provide bulleted findings and source citations."""
            
            chat_prompt = ChatPromptTemplate.from_messages([
                ("system", system_msg),
                ("human", "CONTEXT:\n{context}\n\nQUESTION: {question}")
            ])
            
            chain = chat_prompt | llm
            response = chain.invoke({"context": context_text, "question": prompt})

            # C. Display result
            with st.chat_message("assistant"):
                st.markdown(response.content)
                with st.expander("📚 View Document Citations"):
                    st.text(context_text)
            
            st.session_state.messages.append({"role": "assistant", "content": response.content})
