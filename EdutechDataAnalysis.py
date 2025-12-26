# =========================================================
# DATA CLEANING SCRIPT – CLEANED_MOCK_DATA ONLY
# Author: Charitha Akula
# =========================================================

import pandas as pd
import numpy as np
import os

# 1️⃣ Load the Excel file
file_path = r"C:\Users\CHARITHA\Downloads\Mock_Data.xlsx"   # your file path
df = pd.read_excel(file_path)

# 2️⃣ Remove duplicate rows
df = df.drop_duplicates()

# 3️⃣ Trim spaces and standardize text in all string columns
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].astype(str).str.strip().str.title()

# 4️⃣ Handle missing values based on column type
for col in df.columns:
    if df[col].dtype in ['float64', 'int64']:
        # Fill numeric columns with median
        median_val = df[col].median()
        df[col] = df[col].fillna(median_val)
    else:
        # Fill categorical/text columns with mode
        mode_val = df[col].mode()[0] if not df[col].mode().empty else "Unknown"
        df[col] = df[col].fillna(mode_val)

# 5️⃣ Handle outliers in numeric columns (replace >3σ with median)
for col in df.select_dtypes(include=['float64', 'int64']).columns:
    mean = df[col].mean()
    std = df[col].std()
    upper, lower = mean + 3*std, mean - 3*std
    median = df[col].median()
    df.loc[df[col] > upper, col] = median
    df.loc[df[col] < lower, col] = median

# 6️⃣ Convert date columns automatically
for col in df.columns:
    if "date" in col.lower():
        df[col] = pd.to_datetime(df[col], errors="coerce")

# 7️⃣ Save cleaned dataset only
cleaned_path = os.path.join(os.path.dirname(file_path), "Cleaned_Mock_Data.xlsx")
df.to_excel(cleaned_path, index=False)

print(f"✅ Cleaned dataset saved successfully at:\n{cleaned_path}")
