# Name: Piyush Kumar, ERP: 10965

# Experiment 17: Legal Eligibility Checker

age = int(input("Enter your age: "))
voter_id = input("Do you have a valid Voter ID? (yes/no): ").lower()
license = input("Do you have a valid driving license? (yes/no): ").lower()
print("\n--- Eligibility Results ---")

# Voting Eligibility
if age >= 18 and voter_id == "yes":
    print("Voting: Eligible")
else:
    print("Voting: Not Eligible")

# Driving Eligibility
if age >= 18:
    print("Driving: Eligible to apply for a car license")
else:
    print("Driving: Not Eligible")

# Employment Eligibility
if age >= 18:
    print("Employment: Eligible")
else:
    print("Employment: Not Eligible")
