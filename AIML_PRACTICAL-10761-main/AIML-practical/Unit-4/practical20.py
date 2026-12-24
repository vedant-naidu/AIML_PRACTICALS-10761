
# Experiment 20: Bayesian Network
# Burglary-Alarm Problem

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

# John calling probabilities
P_J = {
    True: 0.90,
    False: 0.05
}

# Mary calling probabilities
P_M = {
    True: 0.70,
    False: 0.01
}

# Function to calculate joint probability
def joint_probability(B, E, A, J, M):

    p_b = P_B if B else (1 - P_B)
    p_e = P_E if E else (1 - P_E)

    p_a = P_A[(B, E)] if A else (1 - P_A[(B, E)])

    p_j = P_J[A] if J else (1 - P_J[A])
    p_m = P_M[A] if M else (1 - P_M[A])

    return p_b * p_e * p_a * p_j * p_m


# Calculate joint probability
joint = joint_probability(
    True, False, True, True, True
)

print("BAYESIAN NETWORK - BURGLARY ALARM")
print("\nJoint Probability:")
print("P(B, not E, A, J, M) =", round(joint, 8))


# Calculate posterior probability P(B | J, M)

numerator = 0
denominator = 0

for B in [True, False]:
    for E in [True, False]:
        for A in [True, False]:

            p = joint_probability(
                B, E, A, True, True
            )

            denominator += p

            if B:
                numerator += p

posterior = numerator / denominator

print("\nPosterior Probability:")
print("P(Burglary | John Calls, Mary Calls) =",
      round(posterior, 6))

print("Percentage =", round(posterior * 100, 2), "%")
