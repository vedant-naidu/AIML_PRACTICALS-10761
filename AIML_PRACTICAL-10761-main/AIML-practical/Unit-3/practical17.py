
# Experiment 17: Legal Eligibility Checker

# Function to check eligibility
def check_eligibility(age):

    print("\n--- Eligibility Results ---")

    # Rule 1: Voting Eligibility
    if age >= 18:
        print("Voting: Eligible")
    else:
        print("Voting: Not Eligible")

    # Rule 2: Driving Eligibility
    if age >= 18:
        print("Driving: Eligible")
    else:
        print("Driving: Not Eligible")

    # Rule 3: Employment Eligibility
    if age >= 18:
        print("Employment: Eligible")
    else:
        print("Employment: Not Eligible")


# Main Program
print("LEGAL ELIGIBILITY CHECKER")

# Take age from user
age = int(input("Enter your age: "))

# Validate age
if age < 0:
    print("Invalid age entered.")

else:
    # Apply rule-based reasoning
    check_eligibility(age)
