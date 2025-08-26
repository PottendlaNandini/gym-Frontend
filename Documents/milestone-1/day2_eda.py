# Day 2: EDA
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Heart_disease_cleveland_new.csv")

print("Shape:", df.shape)
print(df.info())
print(df.describe())

# Target distribution
print(df["target"].value_counts())

# Plot class distribution
sns.countplot(x="target", data=df)
plt.savefig("outputs/class_dist.png")
plt.close()

# Correlation heatmap
sns.heatmap(df.corr(), cmap="coolwarm", annot=False)
plt.savefig("outputs/corr.png")
plt.close()

print("✅ EDA completed, plots saved in outputs/")
