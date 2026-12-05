print("Chatbot: Hi! Ask me something or type 'bye' to quit.")

while True:
    try:
        user = input("You: ").strip().lower()
    except (EOFError, KeyboardInterrupt):
        print("\nChatbot: Goodbye!")
        break

    words = user.replace("?", "").replace("!", "").replace(",", "").replace(".", "").split()

    if any(w in words for w in ("hello", "hi", "hey")):
        print("Chatbot (greeting): Hello! How can I assist you today?")
    elif any(w in words for w in ("who", "what", "about", "info")):
        print("Chatbot (info): I am a rule-based Python chatbot using IF-THEN logic.")
    elif any(w in words for w in ("help", "support", "assist")):
        print("Chatbot (help): Ask who I am, greet me, or type 'bye' to exit.")
    elif any(w in words for w in ("bye", "exit", "quit", "goodbye")):
        print("Chatbot (exit): Goodbye! Take care.")
        break
    else:
        print("Chatbot (unknown): Sorry, I didn't get that. Try asking for help.")
