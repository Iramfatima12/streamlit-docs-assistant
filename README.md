# Streamlit Docs Assistant 📚

A RAG-powered chatbot that answers questions about Streamlit using official documentation, with cited sources.

## Features
- Answers grounded in official Streamlit docs (273 pages)
- Cites sources for every answer
- Gracefully handles out-of-scope questions
- Built with LlamaIndex, HuggingFace embeddings, and Groq (Llama 3.3 70B)

## Tech Stack
- **RAG Framework:** LlamaIndex
- **Embeddings:** BAAI/bge-small-en-v1.5 (local, free)
- **LLM:** Groq API (Llama 3.3 70B)
- **UI:** Streamlit
- **Data:** Scraped from docs.streamlit.io


## Live Demo
https://app-docs-assistant-auahwgxpcs2kfbqesyftx2.streamlit.app/
## Run Locally
\`\`\`bash
pip install -r requirements.txt
streamlit run app.py
\`\`\`