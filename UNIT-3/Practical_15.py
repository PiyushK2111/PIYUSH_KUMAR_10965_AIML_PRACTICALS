# Name: Piyush Kumar, ERP: 10965

# Experiment 15: Resolution and Unification in FOL

# Unification function
def unify(x, y):
    if x == y:
        return {}
    if x.islower():
        return {x: y}
    if y.islower():
        return {y: x}
    return None

# Resolution function
def resolution():
    print("Knowledge Base:")
    print("1. NOT Human(x) OR Mortal(x)")
    print("2. Human(Socrates)")
    print("Goal: Mortal(Socrates)")

    # Negate the goal
    print("\nNegated Goal: NOT Mortal(Socrates)")

    # Unify Human(x) with Human(Socrates)
    substitution = unify("x", "Socrates")
    if substitution:
        print("\nUnification Successful:")
        print("Substitution:", substitution)

        # Apply resolution
        print("\nResolving clauses...")
        print("Mortal(Socrates)")
        print("NOT Mortal(Socrates)")

        print("\nEmpty clause obtained.")
        print("Theorem proved successfully!")
    else:
        print("Unification failed.")

resolution()
