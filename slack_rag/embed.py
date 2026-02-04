import json
import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

# === Config ===
JSON_PATH = 'slack_api_methods.json'
INDEX_PATH = 'slack_faiss.index'
TEXTS_PATH = 'slack_texts.pkl'

# === Load Slack API data ===
with open(JSON_PATH, 'r') as f:
    data = json.load(f)

# Ensure data is a list of dicts with 'name', 'description'
texts = []
for entry in data:
    name = entry.get('name', '')
    desc = entry.get('description', '')
    if desc:
        texts.append(f"{name}: {desc}")

print(f"Loaded {len(texts)} entries.")

# === Generate embeddings ===
model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(texts, show_progress_bar=True)

# === Build FAISS index ===
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

# === Save index and texts ===
faiss.write_index(index, INDEX_PATH)
with open(TEXTS_PATH, 'wb') as f:
    pickle.dump(texts, f)

print(f"✅ FAISS index saved to {INDEX_PATH}")
print(f"✅ Texts saved to {TEXTS_PATH}")
