"""Practical 3: Context-aware rule-based chatbot retaining conversation state."""

import random
import re

RULES = [
    {
        "pattern": r"\b(?:hello|hi|hey)\b",
        "responses": ["Hello!", "Hi there!", "Greetings!"],
        "set_context": None,
    },
    {
        "pattern": r"\bhow are you\b",
        "responses": [
            "I am doing well, thank you!",
            "I am a bot, so I don't have feelings, but I'm ready to help!",
        ],
        "set_context": None,
    },
    {
        "pattern": r"\bwhat(?:'s|s| is) your name\b",
        "responses": [
            "I am a chatbot created to assist you.",
            "You can call me Bot.",
        ],
        "set_context": None,
    },
    {
        "pattern": r"\btell me about ([\w\s-]+?) course\b",
        "responses": [
            "The {course_name} course is a great choice! What would you like to know about it?",
            "Ah, the {course_name} course! Is there anything specific you're curious about?",
        ],
        "set_context": "course_inquiry",
    },
    {
        "pattern": r"\b(?:what about its fees|how much does it cost|fees|cost)\b",
        "responses": [
            "The fees for the {course_name} course are $1200.",
            "The {course_name} course costs $1200. Scholarships are available.",
        ],
        "context": "course_inquiry",
        "keep_context": True,
    },
    {
        "pattern": r"\b(?:how long is it|duration)\b",
        "responses": [
            "The {course_name} course lasts for 3 months.",
            "The duration for the {course_name} course is 3 months.",
        ],
        "context": "course_inquiry",
        "keep_context": True,
    },
    {
        "pattern": r"\b(?:thank you|thanks)\b",
        "responses": ["You're welcome!", "Glad to help!"],
        "set_context": None,
    },
    {
        "pattern": r"\b(?:bye|goodbye)\b",
        "responses": ["Goodbye!", "See you later!"],
        "set_context": None,
    },
]


def get_response(user_input, context):
    cleaned = user_input.lower().strip()
    matched_rule = None
    extracted_info = {}

    if context.get("current_context"):
        for rule in RULES:
            if rule.get("context") == context["current_context"]:
                if re.search(rule["pattern"], cleaned):
                    matched_rule = rule
                    if context.get("course_name"):
                        extracted_info["course_name"] = context["course_name"]
                    break

    if not matched_rule:
        for rule in RULES:
            if rule.get("context") is None:
                match = re.search(rule["pattern"], cleaned)
                if match:
                    matched_rule = rule
                    if match.groups():
                        course = match.group(1).strip()
                        extracted_info["course_name"] = course
                        context["course_name"] = course
                    break

    if not matched_rule:
        return "I'm not sure how to respond to that. Can you rephrase?", context

    response = random.choice(matched_rule["responses"]).format(**extracted_info)

    if matched_rule.get("set_context"):
        context["current_context"] = matched_rule["set_context"]
    elif not matched_rule.get("keep_context"):
        context["current_context"] = None
        context["course_name"] = None

    return response, context


if __name__ == "__main__":
    conversation_context = {"current_context": None, "course_name": None}
    print("Chatbot: Hello! How can I help you today? (Type 'bye' to exit)")

    while True:
        try:
            user_text = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nChatbot: Goodbye!")
            break

        bot_reply, conversation_context = get_response(user_text, conversation_context)
        print(f"Chatbot: {bot_reply}")
        if re.search(r"\b(?:bye|goodbye)\b", user_text.lower()):
            break
