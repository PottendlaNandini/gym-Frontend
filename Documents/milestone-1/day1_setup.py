import os
import pandas as pd

os.makedirs("outputs", exist_ok=True)

df = pd.read_csv("Heart_disease_cleveland_new.csv")
print("✅ Dataset loaded successfully")
print(df.head()) 
print("Shape:", df.shape)
print(df.info())
print(df.describe()) 

df.to_csv("heart.csv", index=False)
print("✅ Dataset loaded ")


