import faiss
import pickle
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

# Load index
index = faiss.read_index("quotes.index")

# Load quotes
with open("quotes.pkl", "rb") as f:
    quotes = pickle.load(f)


def get_relevant_quotes(query, top_k=3):

    query_embedding = model.encode([query])

    distances, indices = index.search(np.array(query_embedding), top_k)

    results = [quotes[i] for i in indices[0]]

    return results