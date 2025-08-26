# Day 5: Feature Engineering
import os              # ✅ Import os to handle directories
import pandas as pd
from sklearn.preprocessing import StandardScaler

# Ensure the output folder exists
os.makedirs("data", exist_ok=True)

# Load your dataset
df = pd.read_csv("Heart_disease_cleveland_new.csv")

# Example derived feature: BMI if weight & height exist
if "weight" in df.columns and "height" in df.columns:
    df["BMI"] = df["weight"] / ((df["height"]/100) ** 2)

# Standardize numeric features
scaler = StandardScaler()
df[df.columns] = scaler.fit_transform(df)

# Save engineered features
df.to_csv("data/heart_features.csv", index=False)
print("✅ Features engineered and saved in data/heart_features.csv")


