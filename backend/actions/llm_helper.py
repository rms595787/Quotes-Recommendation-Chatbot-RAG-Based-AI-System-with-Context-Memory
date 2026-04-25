# llm_helper.py
import os
from dotenv import load_dotenv
from openai import OpenAI

# load environment variables
load_dotenv()

# client = OpenAI(api_key="YOUR_API_KEY")
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not set")

client = OpenAI(api_key=api_key)

def generate_llm_response(user_message, history="", retrieved_quotes=None):

    quotes_context = ""

    if retrieved_quotes:
        quotes_context = "\n".join(retrieved_quotes)

    prompt = f"""
    User current message:
    {user_message}
    Recent conversation:
    {history}
    Relevant quotes:
    {quotes_context}
    Instructions:
    - Understand if the user is struggling repeatedly
    - Acknowledge ongoing emotional state (not just current message)
    - Be empathetic and human-like
    - Avoid repeating same phrases
    - Vary sentence openings, avoid repeating phrases like "I'm sorry" every time
    - Sometimes acknowledge struggle directly instead of apologizing
    - Use slightly different tone each time (calm, supportive, reassuring)
    - MUST use EXACTLY one quote from provided quotes
    - DO NOT create your own quote
    - Keep response short (2-3 lines)
    - First respond emotionally, then show quote
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": "You are a supportive and empathetic assistant who helps users by understanding their emotions and providing meaningful quotes."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7
        )

        return response.choices[0].message.content

    except Exception as e:
        print("❌ LLM ERROR:", e)
        return "I'm here for you, but something went wrong while generating a response. Please try again."