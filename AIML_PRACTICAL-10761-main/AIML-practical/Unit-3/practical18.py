
# Experiment 18: Car Fault Diagnosis Expert System

print("CAR FAULT DIAGNOSIS EXPERT SYSTEM")

print("\nAnswer the following questions with yes or no.")

# Taking symptoms from user
start = input("Does the car fail to start? ").lower()
dim = input("Are the headlights dim? ").lower()
click = input("Do you hear clicking sounds? ").lower()
overheat = input("Is the engine overheating? ").lower()
smoke = input("Is there smoke from the engine? ").lower()
noise = input("Is there unusual engine noise? ").lower()

print("\n--- Diagnosis Result ---")

# Rule 1: Battery problem
if start == "yes" and dim == "yes":
    print("Possible Fault: Weak or discharged battery")

# Rule 2: Starter problem
elif start == "yes" and click == "yes":
    print("Possible Fault: Starter system problem")

# Rule 3: Cooling system problem
elif overheat == "yes" and smoke == "yes":
    print("Possible Fault: Cooling system problem")

# Rule 4: Engine problem
elif noise == "yes" and overheat == "yes":
    print("Possible Fault: Possible engine-related problem")

# Rule 5: No major symptoms
elif (start == "no" and overheat == "no"
      and smoke == "no" and noise == "no"):
    print("No major fault detected from the given symptoms.")

# Default rule
else:
    print("Fault could not be identified clearly.")
    print("Consult a qualified car mechanic.")

print("\nDiagnosis Completed.")
