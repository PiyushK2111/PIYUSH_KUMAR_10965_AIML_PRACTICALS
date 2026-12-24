# Name: Piyush Kumar, ERP: 10965

# Experiment 18: Car Fault Diagnosis Expert System

print("CAR FAULT DIAGNOSIS SYSTEM")
start = input("Does the car start? (yes/no): ").lower()
lights = input("Are headlights dim? (yes/no): ").lower()
click = input("Is there a clicking sound? (yes/no): ").lower()
heat = input("Is the engine overheating? (yes/no): ").lower()
smoke = input("Is black smoke coming out? (yes/no): ").lower()
brake = input("Are brakes making noise? (yes/no): ").lower()
print("\n--- Diagnosis Result ---")

# IF-THEN Production Rules

if start == "no" and lights == "yes":
    print("Fault: Weak or discharged battery")
    print("Solution: Check or recharge the battery")
elif click == "yes":
    print("Fault: Possible battery or starter problem")
    print("Solution: Check battery connections and starter")
elif heat == "yes":
    print("Fault: Cooling system problem")
    print("Solution: Check coolant and radiator")
elif smoke == "yes":
    print("Fault: Possible fuel system problem")
    print("Solution: Inspect the engine and fuel system")
elif brake == "yes":
    print("Fault: Possible worn brake pads")
    print("Solution: Get the braking system inspected")
else:
    print("No specific fault detected")
    print("Consult a qualified mechanic")
