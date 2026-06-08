import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("superstore.csv")

print("First 5 Rows:")
print(df.head())

print("\nDataset Info:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

# Average Bill by Day
plt.figure(figsize=(8,5))
sns.barplot(x='day', y='total_bill', data=df)
plt.title("Average Bill by Day")
plt.savefig("bill_by_day.png")
plt.show()

# Tips Distribution
plt.figure(figsize=(8,5))
sns.histplot(df['tip'], bins=20, kde=True)
plt.title("Tips Distribution")
plt.savefig("tips_distribution.png")
plt.show()

# Total Bill by Gender
plt.figure(figsize=(6,4))
sns.barplot(x='sex', y='total_bill', data=df)
plt.title("Average Bill by Gender")
plt.savefig("bill_by_gender.png")
plt.show()

# Correlation Heatmap
plt.figure(figsize=(6,4))
sns.heatmap(df[['total_bill','tip','size']].corr(),
            annot=True,
            cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")
plt.show()

print("Analysis Completed Successfully!")
