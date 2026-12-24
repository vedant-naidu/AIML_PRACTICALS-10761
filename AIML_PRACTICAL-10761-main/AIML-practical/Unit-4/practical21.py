
# Experiment 21: Uncertain Reasoning

# Function to combine confidence factors
def combine_cf(cf1, cf2):

    return cf1 + cf2 * (1 - cf1)


# Initial confidence values
confidence = 0

print("WEATHER PREDICTION SYSTEM")

# Taking input from user
clouds = input("Are dark clouds present? (yes/no): ")
humidity = input("Is humidity high? (yes/no): ")
wind = input("Are strong winds present? (yes/no): ")

print("\nApplying Rules:")

# Rule 1: Dark clouds
if clouds.lower() == "yes":
    confidence = combine_cf(confidence, 0.6)
    print("Dark Clouds: Rain confidence = 0.6")

# Rule 2: High humidity
if humidity.lower() == "yes":
    confidence = combine_cf(confidence, 0.7)
    print("High Humidity: Rain confidence = 0.7")

# Rule 3: Strong winds
if wind.lower() == "yes":
    confidence = combine_cf(confidence, 0.5)
    print("Strong Winds: Rain confidence = 0.5")

# Display final result
print("\nFinal Confidence Factor:",
      round(confidence, 4))

print("Rain Probability Weight:",
      round(confidence * 100, 2), "%")

if confidence >= 0.7:
    print("Prediction: High chance of rain")

elif confidence >= 0.4:
    print("Prediction: Moderate chance of rain")

else:
    print("Prediction: Low chance of rain")
