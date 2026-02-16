import pandas as pd

# Load Excel dataset
df = pd.read_csv("raw_data.csv")


print("Original Shape:", df.shape)

# Remove duplicates
df = df.drop_duplicates()

# Handle missing values
for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())

for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].fillna(df[col].mode()[0])

# Standardize text
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip().str.lower()

# Fix date column if exists
if "date_added" in df.columns:
    df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

# Clean column names
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Save cleaned data
df.to_csv("cleaned_data.csv", index=False)

print("Cleaning completed successfully ✅")
