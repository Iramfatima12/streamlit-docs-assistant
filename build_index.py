import os
os.environ["USE_TF"] = "0"
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

from dotenv import load_dotenv
from llama_index.core import SimpleDirectoryReader, VectorStoreIndex, Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
load_dotenv()  # Load GROQ_API_KEY from the .env file (used later)

# ---------- STEP 1: Load documents ----------
print("Loading documents from data/ folder...")
documents = SimpleDirectoryReader("data").load_data()
print(f"Total documents loaded: {len(documents)}")

# ---------- STEP 2: Set the embedding model ----------
print("Loading embedding model (the first time may take a while because it will download)...")
embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
Settings.embed_model = embed_model

# ---------- STEP 3: Build the index (chunking + embedding happen automatically) ----------
print("Building index... (this may take a few minutes)")
index = VectorStoreIndex.from_documents(documents, show_progress=True)

# ---------- STEP 4: Save the index to disk (so it does not need to be embedded again) ----------
index.storage_context.persist(persist_dir="storage")
print("Index built and saved to storage/ folder!")