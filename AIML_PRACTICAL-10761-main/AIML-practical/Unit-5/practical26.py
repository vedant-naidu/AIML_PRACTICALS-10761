
# Data Normalization using Min-Max Scaling
# and Standardization

import pandas as pd
from sklearn.preprocessing import MinMaxScaler
from sklearn.preprocessing import StandardScaler

# Create dataset
data = {
    'Age': [20, 25, 30, 35, 40],
    'Salary': [20000, 30000, 40000, 50000, 60000]
}

# Convert into DataFrame
df = pd.DataFrame(data)

print("Original Data:")
print(df)

# Min-Max Scaling
minmax = MinMaxScaler()

minmax_data = minmax.fit_transform(df)

minmax_df = pd.DataFrame(
    minmax_data,
    columns=df.columns
)

print("\nMin-Max Scaling:")
print(minmax_df.round(2))

# Standardization
standard = StandardScaler()

standard_data = standard.fit_transform(df)

standard_df = pd.DataFrame(
    standard_data,
    columns=df.columns
)

print("\nStandardized Data:")
print(standard_df.round(2))
