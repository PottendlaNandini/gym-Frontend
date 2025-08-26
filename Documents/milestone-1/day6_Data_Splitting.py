# Day 6: Data Splitting
import os
import pandas as pd
from sklearn.model_selection import train_test_split

# Ensure output folder exists
os.makedirs("data", exist_ok=True)

df = pd.read_csv("Heart_disease_cleveland_new.csv")

X = df.drop("target", axis=1)
y = df["target"]

# Split the data
X_train, X_temp, y_train, y_temp = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=42
)
X_val, X_test, y_val, y_test = train_test_split(
    X_temp, y_temp, test_size=0.5, stratify=y_temp, random_state=42
)

print("Train:", X_train.shape, "Val:", X_val.shape, "Test:", X_test.shape)

# Save splits
X_train.to_csv("data/X_train.csv", index=False)
y_train.to_csv("data/y_train.csv", index=False)
X_val.to_csv("data/X_val.csv", index=False)
y_val.to_csv("data/y_val.csv", index=False)
X_test.to_csv("data/X_test.csv", index=False)
y_test.to_csv("data/y_test.csv", index=False)

print("✅ Data split and saved in data/")

