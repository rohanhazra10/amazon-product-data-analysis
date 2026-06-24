import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
df=pd.read_csv("amazon.csv")
print(df.head())
print(df.tail())
print(df.info())
print(df.isnull().sum())
print(df['rating_count'].dtype)
df["rating_count"]=df["rating_count"].str.replace(',','')
df['rating_count'] = pd.to_numeric(df['rating_count'], errors='coerce')
df['rating_count'].fillna(df['rating_count'].median(), inplace=True)
print(df.isnull().sum())
print(df.duplicated().sum())
print(df.describe())
print(df.dtypes)
# discounted_price
df['discounted_price'] = (
    df['discounted_price']
    .str.replace('₹', '', regex=False)
    .str.replace(',', '', regex=False)
)
df['discounted_price'] = pd.to_numeric(df['discounted_price'])

# actual_price
df['actual_price'] = (
    df['actual_price']
    .str.replace('₹', '', regex=False)
    .str.replace(',', '', regex=False)
)
df['actual_price'] = pd.to_numeric(df['actual_price'])

# discount_percentage
df['discount_percentage'] = (
    df['discount_percentage']
    .str.replace('%', '', regex=False)
)
df['discount_percentage'] = pd.to_numeric(df['discount_percentage'])

# rating
df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

# rating_count
df['rating_count'] = (
    df['rating_count']
    .astype(str)
    .str.replace(',', '', regex=False)
)
df['rating_count'] = pd.to_numeric(df['rating_count'], errors='coerce')

# Handle missing values
df['rating_count'] = df['rating_count'].fillna(df['rating_count'].median())
df['rating'] = df['rating'].fillna(df['rating'].median())
print(df.isnull().sum())
print(df.dtypes)
sns.set_style("whitegrid")
sns.set_context("notebook")

# Univariate Analysis
plt.figure(figsize=(8,5))

plt.subplot(2,2,1)
sns.histplot(df['rating'], bins=20, kde=True)
plt.title("Rating Distribution")
plt.xlabel("Rating")
plt.ylabel("Frequency")
plt.grid(alpha=0.3)

plt.subplot(2,2,2)
sns.histplot(df['discounted_price'], bins=20, kde=True)
plt.title("Discounted Price Distribution")
plt.xlabel("Price (₹)")
plt.ylabel("Frequency")
plt.grid(alpha=0.3)

plt.subplot(2,2,3)
sns.histplot(df['actual_price'], bins=20, kde=True)
plt.title("Actual Price Distribution")
plt.xlabel("Price (₹)")
plt.ylabel("Frequency")
plt.grid(alpha=0.3)

plt.subplot(2,2,4)
sns.histplot(df['rating_count'], bins=20, kde=True)
plt.title("Rating Count Distribution")
plt.xlabel("Rating Count")
plt.ylabel("Frequency")
plt.grid(alpha=0.3)

plt.suptitle("Univariate Analysis", fontsize=12, fontweight="bold")
plt.tight_layout()
plt.show()


# Bivariate Analysis
plt.figure(figsize=(8,5))

plt.subplot(2,2,1)
sns.scatterplot(
    x="discounted_price",
    y="rating",
    data=df,
    alpha=0.6
)
plt.title("Rating vs Discounted Price")
plt.grid(alpha=0.3)

plt.subplot(2,2,2)
sns.scatterplot(
    x="actual_price",
    y="discounted_price",
    data=df,
    alpha=0.6
)
plt.title("Actual Price vs Discounted Price")
plt.grid(alpha=0.3)

plt.subplot(2,2,3)
sns.scatterplot(
    x="rating_count",
    y="rating",
    data=df,
    alpha=0.6
)
plt.title("Rating Count vs Rating")
plt.grid(alpha=0.3)

plt.suptitle("Bivariate Analysis", fontsize=12, fontweight="bold")
plt.tight_layout()
plt.show()


# Multivariate Analysis
plt.figure(figsize=(6,5))

corr = df[
    [
        'rating',
        'discounted_price',
        'actual_price',
        'discount_percentage',
        'rating_count'
    ]
].corr()

sns.heatmap(
    corr,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Correlation Matrix")
plt.suptitle("Multivariate Analysis", fontsize=12, fontweight="bold")
plt.tight_layout()

plt.show()