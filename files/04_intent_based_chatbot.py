"""Practical 4: Intent-based university chatbot using rule matching and pattern processing."""

import re

PATTERNS = {
    "admission": ["admission", "apply", "enroll", "requirements", "how to get in"],
    "courses": ["courses", "programs", "subjects", "syllabus", "curriculum"],
    "fees": ["fees", "cost", "tuition", "price", "payment"],
    "examination": ["exam", "test", "examination", "schedule", "dates"],
    "timetable": ["timetable", "schedule", "class times", "lectures", "hours"],
    "contact_info": ["contact", "phone", "email", "address", "location", "reach us"],
    "greeting": ["hello", "hi", "hey", "greetings"],
    "goodbye": ["bye", "goodbye", "see you", "exit", "quit", "stop"],
}

RESPONSES = {
    "admission": (
        "For admission details, please visit our admissions page or contact the "
        "admissions office at +1234567890."
    ),
    "courses": (
        "We offer a wide range of courses. You can find the full list and syllabus "
        "on the academic programs section of our official website."
    ),
    "fees": (
        "Information regarding fees and payment schedules is available on the "
        "finance section of our official website."
    ),
    "examination": (
        "Examination schedules and results are posted on the student portal. "
        "Please check regularly for updates."
    ),
    "timetable": (
        "Class timetables can be accessed through your student account on the "
        "university portal."
    ),
    "contact_info": (
        "You can reach us by phone at +1234567890, or email us at "
        "info@university.edu. Our main campus is located at 123 University Ave, "
        "City, Country."
    ),
    "greeting": "Hello! How can I assist you today?",
    "goodbye": "Goodbye! Have a great day!",
    "default": (
        "I'm sorry, I don't understand your query. Could you please rephrase it or "
        "ask about admission, courses, fees, examination, timetable, or contact information."
    ),
}


def classify_intent(query):
    """Classify a user query into a predefined intent based on word-boundary keywords."""
    cleaned = query.lower()
    for intent, intent_patterns in PATTERNS.items():
        for pattern in intent_patterns:
            if re.search(r"\b" + re.escape(pattern) + r"\b", cleaned):
                return intent
    return "default"


if __name__ == "__main__":
    print(
        "Welcome to the University Chatbot! Ask me about admission, courses, fees, "
        "examination, timetable, or contact information. Type 'quit' or 'stop' to exit."
    )
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print(f"\nChatbot: {RESPONSES['goodbye']}")
            break

        intent = classify_intent(user_input)
        print(f"Chatbot: {RESPONSES.get(intent, RESPONSES['default'])}")
        if intent == "goodbye":
            break
