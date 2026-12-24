
# Experiment 19: Bayes' Theorem

# Given probabilities
prior = 0.01
sensitivity = 0.90
false_positive = 0.05

# Calculate conditional probabilities
p_disease = prior
p_no_disease = 1 - prior

# Total probability of positive test
p_positive = (
    sensitivity * p_disease
    + false_positive * p_no_disease
)

# Apply Bayes' Theorem
posterior = (
    sensitivity * prior
) / p_positive

# Display results
print("BAYES THEOREM - DIAGNOSTIC SYSTEM")

print("\nGiven Probabilities:")
print("Prior Probability:", prior)
print("Sensitivity:", sensitivity)
print("False Positive Rate:", false_positive)

print("\nCalculated Probabilities:")
print("Probability of Positive Test:", round(p_positive, 4))

print("Posterior Probability:", round(posterior, 4))

print("\nPercentage Results:")
print("Probability of Disease:",
      round(posterior * 100, 2), "%")

print("Probability of No Disease:",
      round((1 - posterior) * 100, 2), "%")
