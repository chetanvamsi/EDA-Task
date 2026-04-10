import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data.csv")

# Show first rows
print(df.head())

print(df.info())        # structure of data
print(df.describe())   # statistics
print(df.isnull().sum())  # missing values

# Handle missing values
df['Age'].fillna(df['Age'].mean(), inplace=True)
df.dropna(inplace=True)

# Histogram
df['Age'].hist()
plt.title("Age Distribution")
plt.savefig("age_hist.png")
plt.show()

# Boxplot
sns.boxplot(x=df['Age'])
plt.title("Age Boxplot")
plt.savefig("age_boxplot.png")
plt.show()

# Heatmap (fixed)
numeric_df = df.select_dtypes(include=['number'])
sns.heatmap(numeric_df.corr(), annot=True)
plt.title("Correlation Heatmap")
plt.savefig("heatmap.png")
plt.show()
