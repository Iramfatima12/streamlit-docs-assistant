import os
os.environ["USE_TF"] = "0"
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"

print("Step 1")
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
print("Step 2: class imported")

embed_model = HuggingFaceEmbedding(model_name="BAAI/bge-small-en-v1.5")
print("Step 3: embedding model initialized!")

# Let's also run a small test
result = embed_model.get_text_embedding("hello world")
print(f"Step 4: embedding generated, length = {len(result)}")