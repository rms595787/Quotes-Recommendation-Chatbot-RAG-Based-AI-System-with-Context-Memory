# actions.py
from actions.llm_helper import generate_llm_response
from actions.retriever import get_relevant_quotes
from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
from actions.quotes import motivation_quotes, inspiration_quotes, love_quotes, humor_quotes
import random
import requests
import traceback

# Quotes coming from zenquotes.io API
def get_api_quote():
    try:
        response = requests.get("https://zenquotes.io/api/random", timeout=3)

        if response.status_code == 200:
            data = response.json()
            quote = data[0]["q"]
            author = data[0]["a"]

            return f"🌐 Live Quote\n{quote} — {author}"

    except:
        pass

    return None


class ActionSmartQuote(Action):

    def name(self):
        return "action_smart_quote"

    def run(self, dispatcher, tracker, domain):

        user_message = tracker.latest_message.get("text")

        # 🧠 Extract user conversation history
        conversation = [
            event.get("text")
            for event in tracker.events
            if event.get("event") == "user"
        ]

        # Keep last 5 messages (recent context)
        # history = " | ".join(conversation[-5:])
        history = "\n".join(conversation[-5:])
        print("🧠 History:", history)

        try:
            # 🔥 MAIN SYSTEM (RAG)
            relevant_quotes = get_relevant_quotes(user_message)
            print("🔍 Retrieved Quotes:", relevant_quotes)
            print("🧠 User Message:", user_message)

            response = generate_llm_response(user_message=user_message, history=history, retrieved_quotes=relevant_quotes)

            dispatcher.utter_message(text=response)
            return []

        except Exception as e:
            print("❌ RAG ERROR:", e)
            traceback.print_exc()

        try:
            # 🌐 API fallback
            api_quote = get_api_quote()

            if api_quote:
                dispatcher.utter_message(text=api_quote)
                return []

        except Exception as e:
            print("❌ API ERROR:", e)
            traceback.print_exc()

        # 📦 FINAL fallback
        quote = random.choice(motivation_quotes)
        dispatcher.utter_message(text=f"📦 Backup Quote\n{quote}")

        return []