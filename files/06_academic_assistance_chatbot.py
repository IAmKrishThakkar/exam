"""Practical 6: Intelligent academic-assistance chatbot with 10-query evaluation."""

import re

KNOWLEDGE_BASE = {
    "subjects": {
        "mathematics": (
            "Mathematics covers topics like algebra, calculus, geometry, and statistics. "
            "Recommended resources include Khan Academy and MIT OpenCourseWare."
        ),
        "physics": (
            "Physics explores the fundamental principles of the universe, including mechanics, "
            "thermodynamics, electromagnetism, and quantum mechanics. Textbooks by Halliday & Resnick are recommended."
        ),
        "computer science": (
            "Computer Science involves programming, algorithms, data structures, and software "
            "engineering. Python and Java are popular languages, and platforms like LeetCode help with practice."
        ),
        "chemistry": (
            "Chemistry is the study of matter and its properties, focusing on atoms, molecules, "
            "and chemical reactions. Key areas include organic, inorganic, physical, and analytical chemistry."
        ),
        "biology": (
            "Biology is the natural science that studies life and living organisms, including their "
            "physical structure, chemical processes, molecular interactions, and physiological mechanisms."
        ),
    },
    "practicals": {
        "physics lab": (
            "Physics practicals often involve experiments on optics, mechanics (e.g., pendulum), "
            "and circuits. Ensure to follow safety guidelines and proper handling of equipment."
        ),
        "chemistry lab": (
            "Chemistry practicals include titrations, qualitative analysis, and synthesis experiments. "
            "Always wear safety goggles and handle chemicals with care. Report any spills immediately."
        ),
        "programming lab": (
            "Programming practicals require implementing algorithms, data structures, and developing "
            "small applications. Practice debugging and testing your code thoroughly."
        ),
    },
    "assignments": {
        "math assignment 1": (
            "Due October 26th. Covers calculus topics. Refer to chapter 3 of the textbook. "
            "Submission via online portal."
        ),
        "cs project": (
            "Final project for Computer Science, due December 10th. Develop a small application "
            "using Python/Java. Rubric available on the course website."
        ),
        "physics homework": (
            "Weekly physics homework. Solutions to be submitted before the next lecture. "
            "Focus on problem-solving techniques learned in class."
        ),
    },
    "examinations": {
        "midterm exams": (
            "Midterm exams are scheduled for November 15-20. Check the university timetable for "
            "specific dates and venues. Review all lecture notes and practice problems."
        ),
        "final exams": (
            "Final exams will be held in January. The syllabus covers the entire course material. "
            "Past papers are available on the student portal."
        ),
        "exam tips": (
            "For examinations, start studying early, revise regularly, practice past papers, "
            "and ensure you get enough rest before the exam day."
        ),
    },
    "study resources": {
        "online courses": "Coursera, edX, and Udemy offer a wide range of online courses across various subjects.",
        "library": (
            "The university library provides access to textbooks, research papers, and quiet study "
            "spaces. Librarians can assist with research inquiries."
        ),
        "tutoring services": (
            "Free tutoring services are available for various subjects. Check the academic support "
            "center website for schedules and booking information."
        ),
    },
}

GENERAL_CATEGORY_KEYWORDS = {
    "subjects": ["subject", "course", "topic"],
    "practicals": ["practical", "practicals", "lab", "experiment"],
    "assignments": ["assignment", "homework", "project", "due"],
    "examinations": ["exam", "exams", "test", "midterm", "final", "syllabus"],
    "study resources": ["resource", "resources", "study", "help", "library", "online"],
}


def chatbot_response(query):
    cleaned = query.lower()
    words = set(re.findall(r"[a-z0-9]+", cleaned))

    # Step 1: Greetings and general conversation (word-boundary safe)
    if any(re.search(r"\b" + g + r"\b", cleaned) for g in ["hello", "hi", "hey"]):
        return "Hello! How can I assist you with your academic queries today?", "greeting"
    if any(re.search(r"\b" + f + r"\b", cleaned) for f in ["bye", "goodbye"]):
        return "Goodbye! Feel free to ask if you have more questions.", "farewell"
    if "how are you" in cleaned:
        return "I'm a chatbot, so I don't have feelings, but I'm ready to help!", "smalltalk"

    # Step 2a: Direct subject match (unless query specifically asks about practicals/assignments/exams)
    specific_category_words = {
        word
        for cat in ("practicals", "assignments", "examinations")
        for word in GENERAL_CATEGORY_KEYWORDS[cat]
    }
    if not (words & specific_category_words):
        for subject_name, subject_desc in KNOWLEDGE_BASE["subjects"].items():
            if re.search(r"\b" + re.escape(subject_name) + r"\b", cleaned):
                return f"Here's general information about {subject_name}: {subject_desc}", "subject"

    # Step 2b: Exact item key match across remaining categories
    for category, items in KNOWLEDGE_BASE.items():
        if category == "subjects":
            continue
        for item_key, item_value in items.items():
            if re.search(r"\b" + re.escape(item_key) + r"\b", cleaned):
                return f"Here's what I found about {item_key}: {item_value}", category

    # Step 2c: Highest word-overlap item match (skip general subjects already handled in 2a)
    best_score = 0
    best_match = None
    for category, items in KNOWLEDGE_BASE.items():
        if category == "subjects":
            continue
        for item_key, item_value in items.items():
            key_words = {w for w in item_key.split() if len(w) > 2}
            score = len(words & key_words)
            if score > best_score:
                best_score = score
                best_match = (category, item_key, item_value)

    if best_match:
        category, item_key, item_value = best_match
        return f"Here's what I found about {item_key}: {item_value}", category

    # Step 3: General category keyword match
    for category, keywords_list in GENERAL_CATEGORY_KEYWORDS.items():
        if any(kw in words for kw in keywords_list):
            return (
                f"I found information related to {category}. Can you be more specific "
                f"about what you're looking for within {category}?"
            ), f"category:{category}"

    # Step 4: Fallback response
    return (
        "I'm sorry, I couldn't find specific information for that. Could you please "
        "rephrase your query or ask about subjects, practicals, assignments, examinations, "
        "or study resources?"
    ), "fallback"


if __name__ == "__main__":
    queries = [
        "Hello",
        "What is computer science?",
        "Tell me about physics practicals",
        "When is the CS project due?",
        "Tips for final exams",
        "Where can I find online study resources?",
        "What about chemistry?",
        "Do you know anything about biology?",
        "How are you today?",
        "Goodbye",
    ]

    print("--- Chatbot Test Queries ---")
    outcomes = []
    for i, q in enumerate(queries, start=1):
        reply, tag = chatbot_response(q)
        outcomes.append(tag)
        print(f"\nUser ({i}): {q}")
        print(f"Chatbot [{tag}]: {reply}")

    matched = sum(1 for tag in outcomes if tag != "fallback")
    print(f"\n--- Analysis: {matched}/{len(queries)} queries handled without fallback ---")
