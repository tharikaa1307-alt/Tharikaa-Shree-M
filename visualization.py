import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load sample dataset from seaborn
df = sns.load_dataset('titanic')

# --- 1. Histogram: Age Distribution ---
plt.figure(figsize=(8, 5))
sns.histplot(df['age'].dropna(), kde=True, color='skyblue')
plt.title('Distribution of Passenger Age')
plt.xlabel('Age')
plt.ylabel('Count')
plt.grid(True)
plt.tight_layout()
plt.show()

# --- 2. Line Plot: Simulated (Age vs Fare Sorted) ---
df_sorted = df[['age', 'fare']].dropna().sort_values(by='age')
plt.figure(figsize=(10, 5))
plt.plot(df_sorted['age'], df_sorted['fare'], marker='o', linestyle='-', color='green')
plt.title('Fare by Age (Sorted)')
plt.xlabel('Age')
plt.ylabel('Fare')
plt.grid(True)
plt.tight_layout()
plt.show()

# --- 3. Correlation Heatmap ---
plt.figure(figsize=(10, 6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation Heatmap')
plt.tight_layout()
plt.show()

# --- 4. Scatter Plot: Age vs Fare by Class ---
plt.figure(figsize=(8, 5))
sns.scatterplot(data=df, x='age', y='fare', hue='class', palette='Set2')
plt.title('Age vs Fare by Passenger Class')
plt.xlabel('Age')
plt.ylabel('Fare')
plt.grid(True)
plt.tight_layout()
plt.show()

# --- 5. Bar Plot: Average Fare by Class ---
plt.figure(figsize=(8, 5))
sns.barplot(x='class', y='fare', data=df, estimator='mean', palette='viridis')
plt.title('Average Fare by Class')
plt.xlabel('Passenger Class')
plt.ylabel('Average Fare')
plt.tight_layout()
plt.show()
