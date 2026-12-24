# Name: Piyush Kumar, ERP: 10965

# Experiment 19: Bayes' Theorem for Medical Diagnosis

# Prior probabilities
disease = 0.1
no_disease = 0.9

# Conditional probabilities
positive_disease = 0.9
positive_no_disease = 0.2

# Calculate evidence
positive_test = (positive_disease * disease) + (positive_no_disease * no_disease)

# Calculate posterior probability
posterior = (positive_disease * disease) / positive_test

print("P(Disease) =", disease)
print("P(No Disease) =", no_disease)

print("P(Positive | Disease) =", positive_disease)
print("P(Positive | No Disease) =", positive_no_disease)

print("\nP(Positive Test) =", positive_test)

print("P(Disease | Positive) =", round(posterior, 4))
print("Posterior Probability =", round(posterior * 100, 2), "%")
