# Day 3: Cleaning
import pandas as pd
import os
os.makedirs("data", exist_ok=True)
from sklearn.impute import SimpleImputer

df = pd.read_csv("Heart_disease_cleveland_new.csv")

# Fill missing values (mean for numbers)
imputer = SimpleImputer(strategy="mean")
df[df.columns] = imputer.fit_transform(df)

# Remove outliers (simple rule: keep only reasonable age values)
df = df[(df["age"] > 20) & (df["age"] < 100)]

df.to_csv("data/heart_cleaned.csv", index=False)
print("✅ Data cleaned and saved in data/heart_cleaned.csv")
