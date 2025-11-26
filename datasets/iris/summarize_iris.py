import pandas as pd
import os

# Get the directory where this script is located
script_dir = os.path.dirname(os.path.abspath(__file__))

# Load the dataset (CSV is in the same directory as this script)
file_path = os.path.join(script_dir, 'Iris.csv')
df = pd.read_csv(file_path)

print("=" * 80)
print("IRIS DATASET SUMMARY")
print("=" * 80)

# Basic Information
print("\n1. BASIC INFORMATION")
print("-" * 80)
print(f"Dataset Shape: {df.shape[0]} rows × {df.shape[1]} columns")
print(f"\nColumn Names:")
for i, col in enumerate(df.columns, 1):
    print(f"  {i}. {col}")

# Data Types
print(f"\nData Types:")
print(df.dtypes)

# Missing Values
print(f"\n2. MISSING VALUES")
print("-" * 80)
missing = df.isnull().sum()
if missing.sum() == 0:
    print("✓ No missing values found!")
else:
    print(missing[missing > 0])

# First Few Rows
print(f"\n3. FIRST 5 ROWS")
print("-" * 80)
print(df.head())

# Statistical Summary
print(f"\n4. STATISTICAL SUMMARY (Numerical Features)")
print("-" * 80)
numerical_cols = df.select_dtypes(include=['float64', 'int64']).columns
print(df[numerical_cols].describe())

# Species Distribution
print(f"\n5. SPECIES DISTRIBUTION")
print("-" * 80)
if 'Species' in df.columns:
    species_counts = df['Species'].value_counts()
    print(species_counts)
    print(f"\nSpecies Proportions:")
    print(df['Species'].value_counts(normalize=True) * 100)

# Memory Usage
print(f"\n6. MEMORY USAGE")
print("-" * 80)
print(f"Total Memory: {df.memory_usage(deep=True).sum() / 1024:.2f} KB")

print("\n" + "=" * 80)
print("Summary Complete!")
print("=" * 80)

