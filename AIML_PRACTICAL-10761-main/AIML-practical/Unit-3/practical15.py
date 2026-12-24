
# Experiment 15: Resolution and Unification

# Function for unification
def unify(x, y, substitution):

    if x == y:
        return substitution

    if x.islower():
        substitution[x] = y
        return substitution

    if y.islower():
        substitution[y] = x
        return substitution

    return None


# Function for resolution
def resolution():

    # Knowledge Base
    # Human(x) -> Mortal(x)
    # Human(Socrates)

    print("Knowledge Base:")
    print("1. All humans are mortal")
    print("2. Socrates is a human")

    # Negated goal
    print("\nGoal: Mortal(Socrates)")
    print("Negated Goal: NOT Mortal(Socrates)")

    # Unification
    substitution = unify("x", "Socrates", {})

    print("\nUnification:")
    print("Substitution:", substitution)

    if substitution is not None:

        print("\nApplying Resolution:")

        print("1. NOT Human(x) OR Mortal(x)")
        print("2. Human(Socrates)")
        print("3. NOT Mortal(Socrates)")

        print("\nAfter substitution x = Socrates:")

        print("NOT Human(Socrates) OR Mortal(Socrates)")
        print("Human(Socrates)")
        print("NOT Mortal(Socrates)")

        print("\nResolving clauses:")

        print("Human(Socrates) and NOT Human(Socrates)")
        print("Mortal(Socrates) and NOT Mortal(Socrates)")

        print("\nEmpty Clause (Contradiction) Derived!")
        print("Therefore, Socrates is Mortal.")
        print("Theorem Proved Successfully.")

    else:
        print("Unification Failed.")


# Main program
resolution()
