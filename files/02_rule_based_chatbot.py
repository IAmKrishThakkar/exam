"""Practical 2: Rule-based chatbot using facts, keywords, and IF-THEN rules."""

import re

RULES = {
    "greeting": (
        ["hello", "hi", "hey", "greetings"],
        "Hello! How can I help you today?",
    ),
    "information": (
        ["who", "what", "info", "about"],
        "I am a rule-based chatbot designed to demonstrate simple intent identification.",
    ),
    "help": (
        ["help", "support", "assist"],
        "Sure! You can ask me who I am, say hello, or type 'bye' to exit.",
    ),
    "exit": (
        ["bye", "exit", "quit", "goodbye"],
        "Goodbye! Have a great day.",
    ),
}


def chatbot_response(user_input):
    cleaned = user_input.lower()
    for intent, (keywords, response) in RULES.items():
        if any(re.search(r"\b" + re.escape(kw) + r"\b", cleaned) for kw in keywords):
            return response, intent
    return "I'm sorry, I don't understand that. Could you try rephrasing?", "unknown"


def start_chat():
    print("Chatbot: Hello! Type 'bye' to stop the conversation.")
    while True:
        try:
            user_text = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nChatbot: Goodbye! Have a great day.")
            break
        response, intent = chatbot_response(user_text)
        print(f"Chatbot (Intent: {intent}): {response}")
        if intent == "exit":
            break


if __name__ == "__main__":
    test_inputs = [
        "Hi there!",
        "What are you?",
        "I need some help",
        "See you later, bye!",
    ]
    print("=== DEMO TEST CONVERSATION ===")
    for text in test_inputs:
        resp, detected_intent = chatbot_response(text)
        print(f"User: {text}")
        print(f"Chatbot (Intent: {detected_intent}): {resp}\n")

    print("=== INTERACTIVE CHAT ===")
    start_chat()
