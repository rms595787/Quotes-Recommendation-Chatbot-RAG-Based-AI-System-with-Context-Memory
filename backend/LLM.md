# Current System

👉 Current system is rule-based + random selection + API fallback
👉 We’ll convert it into LLM + RAG + personalization system

✅ What’s Good
Clean Rasa intent structure
Proper action separation (action_motivation_quote, etc.)
API + fallback logic already exists
Large dataset already available
Chat UI is strong (ChatGPT-like)

# Now updating with LLM

1. install openai
   - to install activate the `backend/venv`

     ```
     cd backend
     source venv/bin/activate
     pip install openai
     ```

### Note
- currently we are having this flow `API → LLM → Local fallback` for calling for quote
- first from `api`, then from `llm`, if both doesn't work the `locally stored quotes`