"""Practical 5: Rule-based recommendation chatbot using forward chaining."""

facts = set()
rules = []


def add_fact(fact):
    facts.add(fact)


def define_rule(condition, action):
    rules.append({"condition": set(condition), "action": action})


def forward_chaining(initial_facts, all_rules):
    current_facts = set(initial_facts)
    fired_rules = []
    new_fact_derived = True

    while new_fact_derived:
        new_fact_derived = False
        for rule in all_rules:
            condition_met = rule["condition"].issubset(current_facts)
            action_fact = rule["action"]
            if condition_met and action_fact not in current_facts:
                current_facts.add(action_fact)
                fired_rules.append(rule)
                new_fact_derived = True
                break

    return current_facts, fired_rules


if __name__ == "__main__":
    print("Knowledge base structures initialized.")
    print("Forward chaining function defined.")

    facts.clear()
    rules.clear()
    add_fact("user_prefers_action")
    add_fact("user_likes_thrillers")
    print("Initial facts added:", sorted(facts))

    define_rule(["user_prefers_action", "user_likes_thrillers"], "recommend_action_thriller_movie")
    define_rule(["user_prefers_comedy", "user_wants_light_hearted"], "recommend_comedy_movie")
    define_rule(["user_likes_sci_fi", "user_wants_intellectual_stimulus"], "recommend_sci-fi_book")
    define_rule(["user_prefers_action", "user_likes_fast_pace"], "recommend_action_game")
    define_rule(["recommend_action_thriller_movie"], "recommend_movie")
    define_rule(["recommend_comedy_movie"], "recommend_movie")
    define_rule(["recommend_sci-fi_book"], "recommend_book")
    define_rule(["recommend_action_game"], "recommend_game")
    define_rule(["recommend_movie"], "recommend_entertainment")
    define_rule(["recommend_book"], "recommend_entertainment")
    define_rule(["recommend_game"], "recommend_entertainment")

    print("\nRules defined:", len(rules))
    print("Starting forward chaining...")

    derived_facts, fired_rules_sequence = forward_chaining(facts, rules)

    print("\n--- Inference Results ---")
    print("All derived facts:")
    for fact in sorted(derived_facts):
        print(f"- {fact}")

    print("\nRecommendations:")
    recommendations = [
        f for f in derived_facts
        if f.startswith("recommend_") and f != "recommend_entertainment"
    ]
    if recommendations:
        for rec in sorted(recommendations):
            print(f"- {rec.replace('recommend_', '').replace('_', ' ').capitalize()}")
    else:
        print("No specific recommendations derived based on current facts.")

    print("\n--- Rules Fired Sequence ---")
    if fired_rules_sequence:
        for i, rule in enumerate(fired_rules_sequence, start=1):
            condition_str = " AND ".join(sorted(rule["condition"]))
            print(f"Rule {i} Fired: IF ({condition_str}) THEN ({rule['action']})")
    else:
        print("No rules were fired to derive new facts.")
