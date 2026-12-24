# Name: Piyush Kumar, ERP: 10965

# Experiment 21: Uncertain Reasoning using Confidence Factors

# Confidence values
fever = 0.7
cough = 0.6
headache = 0.5

# Calculate combined confidence
cf1 = fever + cough * (1 - fever)
cf2 = cf1 + headache * (1 - cf1)

print("Uncertain Reasoning System")

print("Fever Confidence:", fever)
print("Cough Confidence:", cough)
print("Headache Confidence:", headache)

print("\nCombined Confidence Factor:", round(cf2, 2))

print("Overall Confidence:",
      round(cf2 * 100, 2), "%")

if cf2 >= 0.8:
    print("Conclusion: High possibility of infection")
elif cf2 >= 0.5:
    print("Conclusion: Moderate possibility of infection")
else:
    print("Conclusion: Low possibility of infection")
