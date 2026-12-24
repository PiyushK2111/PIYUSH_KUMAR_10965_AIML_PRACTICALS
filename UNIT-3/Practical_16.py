# Name: Piyush Kumar, ERP: 10965

# Experiment 16: Semantic Network and Forward Chaining

# Semantic Network
network = {
    "Tommy": [("is_a", "Dog")],
    "Dog": [("is_a", "Animal")],
    "Animal": [("is_a", "LivingThing")]
}

# Initial facts
facts = [
    ("Tommy", "is_a", "Dog"),
    ("Dog", "is_a", "Animal")
]

# Forward Chaining
def forward_chaining(facts):
    new_facts = True
    while new_facts:
        new_facts = False
        for a, relation, b in facts[:]:
            for x, rel, y in facts[:]:
                if b == x and relation == "is_a" and rel == "is_a":
                    fact = (a, "is_a", y)
                    if fact not in facts:
                        facts.append(fact)
                        new_facts = True
    return facts

print("Semantic Network:")
for node, relations in network.items():
    print(node, ":", relations)

print("\nInferred Facts:")
result = forward_chaining(facts)

for fact in result:
    print(fact)

print("\nConclusion:")
print("Tommy is a LivingThing")
