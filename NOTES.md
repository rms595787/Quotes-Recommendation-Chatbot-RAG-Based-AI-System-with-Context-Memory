# 🧠 PROJECT: Quotes Recommendation Chatbot (RAG + Memory)

---

# 🚀 1. PROJECT OVERVIEW

### 🎯 Goal

Build an **intelligent chatbot** that:

* Understands user mood
* Retrieves relevant quotes (RAG)
* Generates human-like responses (LLM)
* Maintains conversation memory
* Has fallback mechanisms

---

# 🧩 2. FINAL SYSTEM ARCHITECTURE

```text
User (Frontend - React)
        ↓
Rasa Backend (Intent + Routing)
        ↓
Custom Action (actions.py)
        ↓
[Step 1] Retrieve relevant quotes (FAISS)
        ↓
[Step 2] Pass context + history to LLM
        ↓
[Step 3] Generate response
        ↓
Fallback → API → Local dataset
        ↓
Return response to UI
```

---

# 🧱 3. PROJECT STRUCTURE (IMPORTANT)

### 📂 Backend

```
backend/
│
├── actions/
│   ├── actions.py          → Main logic (brain of chatbot)
│   ├── llm_helper.py       → LLM interaction (OpenAI)
│   ├── retriever.py        → RAG logic (FAISS search)
│   ├── quotes.py           → Local dataset fallback
│
├── data/
│   ├── nlu.yml             → Intent training data
│   ├── stories.yml         → Conversation flow
│   ├── rules.yml           → Fixed rules (greet, fallback)
│
├── domain.yml              → Intents + actions mapping
├── config.yml              → Rasa pipeline config
├── endpoints.yml           → Action server config
├── models/                 → Trained Rasa model
├── .env                    → API keys
```

---

### 📂 Frontend

```
frontend/
│
├── src/
│   ├── components/
│   │   ├── ChatWindow.js   → Chat UI
│   │   ├── Message.js      → Message rendering
│   │   ├── Sidebar.js      → Chat history
│   │
│   ├── App.js              → Main app
│   ├── index.js            → Entry point
```

---

# 🔄 4. DEVELOPMENT PHASES (STEP BY STEP)

---

# 🟢 PHASE 1 — BASIC CHATBOT (RASA)

### ✅ What we built:

* Intent-based chatbot
* Static responses

### 📚 Concepts:

* NLP (intent classification)
* Training data (NLU)

### 📂 Files used:

* `nlu.yml`
* `stories.yml`
* `domain.yml`

---

# 🟡 PHASE 2 — API + FALLBACK SYSTEM

### ✅ What we added:

* External API (ZenQuotes)
* Local dataset fallback

### 📚 Concepts:

* API calls (`requests`)
* Fault tolerance

### 📂 Files:

* `actions.py`
* `quotes.py`

---

# 🔵 PHASE 3 — LLM INTEGRATION

### ✅ What we added:

* OpenAI integration
* Dynamic responses

### 📚 Concepts:

* Prompt engineering
* LLM generation

### 📂 Files:

* `llm_helper.py`

---

# 🔴 PHASE 4 — RAG (Retrieval-Augmented Generation)

### ✅ What we added:

* FAISS vector database
* Semantic search
* Context grounding

### 📚 Concepts:

* Embeddings
* Similarity search
* RAG pipeline

### 📂 Files:

* `retriever.py`

---

### 🔥 RAG FLOW:

```text
User input → embedding → search FAISS → retrieve quotes → pass to LLM
```

---

# 🟣 PHASE 5 — MEMORY (CONTEXT-AWARE AI)

### ✅ What we added:

* Conversation history
* Context-aware responses

### 📚 Concepts:

* Session memory
* Context passing

### 📂 Files:

* `actions.py`

---

### 🧠 Memory Logic:

```python
conversation = [
    event.get("text")
    for event in tracker.events
    if event.get("event") == "user"
]

history = "\n".join(conversation[-5:])
```

---

# ⚙️ 5. CORE FILE EXPLANATION

---

## 🧠 `actions.py` (MOST IMPORTANT)

### Role:

* Main decision-maker
* Controls full pipeline

### Flow:

```text
1. Get user message
2. Extract history
3. Retrieve quotes (RAG)
4. Call LLM
5. If fail → API
6. If fail → local quotes
```

---

## 🤖 `llm_helper.py`

### Role:

* Talks to OpenAI
* Builds prompt

### Key responsibilities:

* Combine:

  * user message
  * history
  * retrieved quotes
* Generate response

---

## 🔍 `retriever.py`

### Role:

* Finds relevant quotes

### Concepts:

* Embeddings
* FAISS search

---

## 📚 `quotes.py`

### Role:

* Backup dataset

---

## 🧾 `nlu.yml`

### Role:

* Defines user intents

Example:

```yaml
- intent: motivation
  examples:
    - i feel like giving up
```

---

## 🔄 `stories.yml`

### Role:

* Maps intent → action

---

## 📏 `rules.yml`

### Role:

* Fixed responses (greet, goodbye)

---

## 🌐 `frontend`

### Role:

* UI
* Chat experience
* Chat history

---

# 🧠 6. CORE CONCEPTS USED

---

## 🔥 RAG (Retrieval-Augmented Generation)

👉 Combines:

* Retrieval (FAISS)
* Generation (LLM)

👉 Why?

* Reduce hallucination
* Improve accuracy

---

## 🧠 LLM

👉 Used for:

* Natural responses
* Emotional understanding

---

## 🔍 FAISS

👉 Used for:

* Fast similarity search

---

## 🧠 Memory

👉 Makes chatbot:

```text
Not stateless → but conversational
```

---

## 🔁 Fallback System

```text
RAG → API → Local dataset
```

👉 Ensures:

* Reliability
* No failure response

---

# ⚙️ 7. HOW TO RUN THE PROJECT

---

## 🔧 Backend

```bash
cd backend
source venv/bin/activate
rasa train
rasa run
rasa run actions
```

---

## 🔧 Frontend

```bash
cd frontend
npm install
npm start
```

---

## 🌐 Access

```text
http://localhost:3000
```

---

# 🔐 8. ENV SETUP

### `.env`

```
OPENAI_API_KEY=your_key_here
```

---

# 🔧 9. HOW TO MODIFY / EXTEND

---

## ➕ Add new intent

Edit:

```yaml
nlu.yml
```

---

## ➕ Change behavior

Edit:

```python
actions.py
```

---

## ➕ Improve responses

Edit:

```python
llm_helper.py
```

---

## ➕ Improve retrieval

Edit:

```python
retriever.py
```

---

## ➕ UI changes

Edit:

```js
frontend/src/components/
```

---

# 🧪 10. TESTING FLOW

Test cases:

```text
i feel like giving up
nothing is working
i am tired now
```

Expected:

* Context-aware response
* Emotional continuity

---

# 🚀 11. FINAL SYSTEM CAPABILITIES

---

✅ Understands user intent
✅ Retrieves relevant data (RAG)
✅ Generates human-like responses
✅ Maintains conversation context
✅ Handles failures gracefully
✅ Full-stack implementation

---

# 🏁 FINAL SUMMARY

You built:

```text
A context-aware, RAG-based AI chatbot with memory and fallback system
```

---

# 💼 INTERVIEW ONE-LINER

Use this:

👉
**“I built a context-aware RAG chatbot using FAISS and LLM with session-based memory to deliver personalized and grounded responses.”**

---