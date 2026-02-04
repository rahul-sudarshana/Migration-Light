import pickle
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import subprocess

# Load saved index and texts
print("🔁 Loading FAISS index and Slack texts...")
index = faiss.read_index("slack_faiss.index")
with open("slack_texts.pkl", "rb") as f:
    texts = pickle.load(f)

# Load the sentence transformer model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Take user query
query = input("\n🔍 Ask your Slack API question: ")

# Embed the query
query_embedding = model.encode([query])
query_embedding = np.array(query_embedding).astype("float32")

# Search top 5 results
D, I = index.search(query_embedding, k=5)

# Get the top matching chunks
retrieved_chunks = [texts[i] for i in I[0] if i < len(texts)]

# Join documentation safely outside the f-string
joined_docs = "\n\n".join(retrieved_chunks)

# Prepare prompt for LLaMA
prompt = (
    "You are a Slack API expert. Answer the following question using ONLY the retrieved documentation below.\n\n"
    f"User Query:\n{query}\n\n"
    f"Slack Documentation:\n{joined_docs}\n\n"
    "Answer:"
)

# Run the prompt through LLaMA 3 locally via Ollama
print("\n🤖 Generating answer from LLaMA 3...\n")
result = subprocess.run(
    ["ollama", "run", "llama3"],
    input=prompt.encode("utf-8"),
    stdout=subprocess.PIPE,
)

print(result.stdout.decode("utf-8"))
