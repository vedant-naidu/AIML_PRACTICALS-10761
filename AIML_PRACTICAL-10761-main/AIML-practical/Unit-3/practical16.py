
# Experiment 16: Semantic Network and Forward Chaining

# Semantic Network using Dictionary
knowledge = {
    "Dog": {
        "is_a": "Animal",
        "has": "Four Legs"
    },
    "Animal": {
        "is_a": "Living Thing"
    },
    "Cat": {
        "is_a": "Animal"
    }
}

# Initial Facts
facts = {
    ("Dog", "is_a", "Animal"),
    ("Dog", "has", "Four Legs"),
    ("Animal", "is_a", "Living Thing"),
    ("Cat", "is_a", "Animal")
}

# Forward Chaining Function
def forward_chaining(facts):

    new_fact_added = True

    while new_fact_added:

        new_fact_added = False

        for fact in list(facts):

            subject, relation, obj = fact

            # Rule: If A is B and B is C,
            # then A is C
            if relation == "is_a":

                for fact2 in list(facts):

                    s2, r2, o2 = fact2

                    if obj == s2 and r2 == "is_a":

                        new_fact = (subject, "is_a", o2)

                        if new_fact not in facts:

                            facts.add(new_fact)

                            print("New Fact Inferred:", new_fact)

                            new_fact_added = True

    return facts


# Display Semantic Network
print("Semantic Network:")

for subject, relation, obj in sorted(facts):
    print(subject, "--", relation, "-->", obj)

# Apply Forward Chaining
print("\nApplying Forward Chaining:")

result = forward_chaining(facts)

# Display Final Knowledge
print("\nFinal Knowledge Base:")

for fact in sorted(result):
    print(fact)

# Check inferred fact
if ("Dog", "is_a", "Living Thing") in result:
    print("\nInference Successful!")
    print("Dog is a Living Thing.")
