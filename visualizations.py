
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the books dataset
df = pd.read_csv("dataset/books_dataset.csv")

# Display first five records
print("BOOK DATASET")
print(df.head())

# Display column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())

# Display dataset information
print("\nDATASET INFORMATION")
print(df.info())

print("\nDataset loaded successfully!")

# Convert Price column into numeric values
df["Price"] = pd.to_numeric(
    df["Price"].astype(str).str.replace(
        r"[^\d.]", "", regex=True
    ),
    errors="coerce"
)

# Create price distribution chart
plt.figure(figsize=(10, 5))

sns.histplot(
    data=df,
    x="Price",
    bins=20,
    kde=True
)

plt.title("Distribution of Book Prices")
plt.xlabel("Book Price")
plt.ylabel("Number of Books")

plt.tight_layout()
plt.show()

# Book Availability Analysis
plt.figure(figsize=(9, 5))

sns.countplot(
    data=df,
    x="Availability"
)

plt.title("Book Availability Analysis")
plt.xlabel("Availability")
plt.ylabel("Number of Books")
plt.xticks(rotation=30)

plt.tight_layout()
plt.show()
