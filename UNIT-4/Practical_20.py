# Name: Piyush Kumar, ERP: 10965

# Experiment 20: Bayesian Network - Burglary Alarm

# Prior probabilities
P_B = 0.001
P_E = 0.002

# Conditional Probability Table of Alarm
P_A = {
    (True, True): 0.95,
    (True, False): 0.94,
    (False, True): 0.29,
    (False, False): 0.001
}

# Probability of John calling
P_J = {True: 0.90, False: 0.05}

# Probability of Mary calling
P_M = {True: 0.70, False: 0.01}

# Calculate joint probability
def joint(b, e, a, j, m):
    pb = P_B if b else 1 - P_B
    pe = P_E if e else 1 - P_E
    pa = P_A[(b, e)] if a else 1 - P_A[(b, e)]
    pj = P_J[a] if j else 1 - P_J[a]
    pm = P_M[a] if m else 1 - P_M[a]
    return pb * pe * pa * pj * pm

# Calculate total probability of evidence
total = 0
burglary = 0
for b in [True, False]:
    for e in [True, False]:
        for a in [True, False]:
            p = joint(b, e, a, True, True)
            total += p
            if b:
                burglary += p

# Display results
print("Bayesian Network: Burglary Alarm")
print("Joint Probability:")
print("P(B, E, A, J, M) =",
      joint(True, True, True, True, True))

print("\nEvidence Probability:")
print("P(J, M) =", round(total, 8))

print("\nPosterior Probability:")
print("P(B | J, M) =", round(burglary / total, 4))

print("Burglary Probability =",
      round((burglary / total) * 100, 2), "%")
