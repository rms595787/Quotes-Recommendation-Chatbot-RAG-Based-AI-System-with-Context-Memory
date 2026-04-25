from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from actions.quotes import motivation_quotes, inspiration_quotes, love_quotes, humor_quotes
import pickle

model = SentenceTransformer('all-MiniLM-L6-v2')

# Combine all quotes
all_quotes = motivation_quotes + inspiration_quotes + love_quotes + humor_quotes

# Convert to embeddings
embeddings = model.encode(all_quotes)

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))

# Save index
faiss.write_index(index, "quotes.index")

# Save quotes
with open("quotes.pkl", "wb") as f:
    pickle.dump(all_quotes, f)

print("✅ Embeddings created successfully")