import os
os.environ["USE_TF"] = "0"
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

from dotenv import load_dotenv
from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.llms.groq import Groq

load_dotenv()

# ---------- Set the embedding model (it should match the one used during indexing) ----------
Settings.embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")

# ---------- Set the LLM (Groq) ----------
Settings.llm = Groq(model="llama-3.3-70b-versatile", api_key=os.getenv("GROQ_API_KEY"))

# ---------- Load the saved index ----------
print("Loading index from storage...")
storage_context = StorageContext.from_defaults(persist_dir="storage")
index = load_index_from_storage(storage_context)
print("Index loaded!")

# ---------- Create the query engine ----------
query_engine = index.as_query_engine(similarity_top_k=3)

# ---------- Test query ----------
question = "What is the capital of France and how do I bake a chocolate cake?"
response = query_engine.query(question)

print("\n--- ANSWER ---")
print(response)

print("\n--- SOURCES ---")
for node in response.source_nodes:
    print(f"- {node.metadata.get('file_name', 'unknown')} (score: {node.score:.3f})")