import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8')
sns.set_palette("husl")

# Read the dataset with different encodings
print("Loading Superstore dataset...")
encodings = ['utf-8', 'latin1', 'cp1252', 'iso-8859-1']
df = None

for encoding in encodings:
    try:
        df = pd.read_csv('Sample - Superstore.csv', encoding=encoding)
        print(f"Successfully loaded with {encoding} encoding")
        break
    except UnicodeDecodeError:
        continue

if df is None:
    print("Failed to load the file with any encoding. Trying with error handling...")
    df = pd.read_csv('Sample - Superstore.csv', encoding='utf-8', errors='ignore')

# Display basic information
print(f"\nDataset Shape: {df.shape}")
print(f"Columns: {list(df.columns)}")
print(f"\nFirst few rows:")
print(df.head())

# Data cleaning and preprocessing
print(f"\nData Types:")
print(df.dtypes)

# Convert date columns to datetime with flexible parsing
if 'Order Date' in df.columns:
    df['Order Date'] = pd.to_datetime(df['Order Date'], format='mixed')
    df['Year'] = df['Order Date'].dt.year
    df['Month'] = df['Order Date'].dt.month
    df['Quarter'] = df['Order Date'].dt.quarter

if 'Ship Date' in df.columns:
    df['Ship Date'] = pd.to_datetime(df['Ship Date'], format='mixed')

# Basic statistics
print(f"\nBasic Statistics:")
print(df.describe())

# Check for missing values
print(f"\nMissing Values:")
print(df.isnull().sum())

# Save cleaned data
df.to_csv('cleaned_superstore.csv', index=False)
print(f"\nCleaned data saved to 'cleaned_superstore.csv'") 