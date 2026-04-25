# Current System after LLM Integration

- User → Rasa → Custom Action → LLM → Contextual Response → UI
- LLM → Generates from its own knowledge
  - Right now:
    - 👉 LLM is guessing based on prompt
  - Next:
    - 👉 LLM will use your data intelligently (RAG)

# Integrating Vector DB + RAG (Retrieval Augmented Generation)

```
    User Input
       ↓
    Embedding
       ↓
    FAISS Vector DB
       ↓
    Top Relevant Quotes
       ↓
    LLM (with context)
       ↓
    Final Response
```

1. install dependencies
   ```
   python -m pip install faiss-cpu sentence-transformers
   ```
2. create file `backend/embeddings.py`
