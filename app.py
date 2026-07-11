import os
os.environ["USE_TF"] = "0"
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

import streamlit as st
from dotenv import load_dotenv
from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.groq import Groq

load_dotenv()

st.set_page_config(page_title="Streamlit Docs Assistant", page_icon="📚")

# ---------- Load the index once and cache it so it does not reload repeatedly ----------
@st.cache_resource
def load_query_engine():
    Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
    Settings.llm = Groq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"))
    storage_context = StorageContext.from_defaults(persist_dir="storage")
    index = load_index_from_storage(storage_context)
    return index.as_query_engine(similarity_top_k=3)

query_engine = load_query_engine()

# ---------- UI ----------
st.title("📚 Streamlit Docs Assistant")
st.caption("Ask anything about Streamlit — answers are grounded in official docs with sources.")

# Example questions
st.markdown("**Try asking:**")
col1, col2 = st.columns(2)
with col1:
    if st.button("How does st.cache_data work?"):
        st.session_state.question = "How does st.cache_data work?"
    if st.button("What is st.session_state used for?"):
        st.session_state.question = "What is st.session_state used for?"
with col2:
    if st.button("How do I deploy a Streamlit app?"):
        st.session_state.question = "How do I deploy a Streamlit app?"
    if st.button("What chart types does Streamlit support?"):
        st.session_state.question = "What chart types does Streamlit support?"

# ---------- Chat history ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

# If an example button is clicked
# Always call chat input so the widget never disappears
chat_box_input = st.chat_input("Ask a question about Streamlit...")

# If an example button is clicked, that question takes priority
if "question" in st.session_state:
    user_input = st.session_state.pop("question")
else:
    user_input = chat_box_input

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg["role"] == "assistant" and "sources" in msg:
            with st.expander("Sources"):
                for s in msg["sources"]:
                    st.write(f"- {s}")

# Process a new question
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.write(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = query_engine.query(user_input)
            sources = list(set(
                node.metadata.get("file_name", "unknown")
                for node in response.source_nodes
            ))
            st.write(str(response))
            with st.expander("Sources"):
                for s in sources:
                    st.write(f"- {s}")

    st.session_state.messages.append({
        "role": "assistant",
        "content": str(response),
        "sources": sources
    })