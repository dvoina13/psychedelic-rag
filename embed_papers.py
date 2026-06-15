import json
import chromadb
from sentence_transformers import SentenceTransformer

# Load papers
with open("papers.json") as f:
    papers = json.load(f)

print(f"Loaded {len(papers)} papers")

# Load embedding model (downloads ~90MB, cached after first run)
print("Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")

# Set up ChromaDB (persists to disk)
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection("psychedelics")

# Embed and store
print("Embedding papers...")
documents = [f"{p['title']}\n\n{p['abstract']}" for p in papers]
ids = [p["pmid"] for p in papers]
metadatas = [{"title": p["title"], "year": p["year"], "pmid": p["pmid"]} for p in papers]

embeddings = model.encode(documents, show_progress_bar=True)

collection.add(
    documents=documents,
    embeddings=embeddings.tolist(),
    ids=ids,
    metadatas=metadatas
)

print(f"Stored {collection.count()} papers in ChromaDB")
