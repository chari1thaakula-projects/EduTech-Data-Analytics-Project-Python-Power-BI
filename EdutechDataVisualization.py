import pandas as pd
import matplotlib.pyplot as plt

# Load the Excel file
df = pd.read_excel("Cleaned_Mock_Data.xlsx")

# Optional: Print original column names
print("Original column names:\n", df.columns.tolist())

# Standardize column names: lowercase, underscores instead of spaces
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

# Print standardized column names to verify
print("Cleaned column names:\n", df.columns.tolist())

# ----------------------------------------
# ✅ 1. Conversion Rate by Region
# ----------------------------------------

if 'region' in df.columns and 'lead_id' in df.columns and 'lead_status' in df.columns:
    total_leads = df.groupby('region')['lead_id'].nunique()
    converted_leads = df[df['lead_status'].str.lower() == 'converted'].groupby('region')['lead_id'].nunique()
    conversion_rate = (converted_leads / total_leads) * 100

    # Plot
    plt.figure(figsize=(10, 6))
    plt.bar(conversion_rate.index, conversion_rate.values, color='skyblue')
    plt.title("Conversion Rate by Region")
    plt.xlabel("Region")
    plt.ylabel("Conversion Rate (%)")
    plt.xticks(rotation=45)
    plt.ylim(0, 100)
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig("conversion_rate_by_region.png", dpi=300)
    plt.show()
else:
    print("❌ Required columns missing for Conversion Rate by Region.")

# ----------------------------------------
# ✅ 2. Sales Performance by Salesperson
# ----------------------------------------

if 'salesperson' in df.columns and 'sales_amount' in df.columns:
    sales_by_person = df.groupby('salesperson')['sales_amount'].sum().sort_values(ascending=True)

    # Plot
    plt.figure(figsize=(10, 6))
    plt.barh(sales_by_person.index, sales_by_person.values, color='lightgreen')
    plt.title("Sales Performance by Salesperson")
    plt.xlabel("Total Sales Amount")
    plt.ylabel("Salesperson")
    plt.grid(axis='x', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig("sales_by_salesperson.png", dpi=300)
    plt.show()
else:
    print("❌ Required columns missing for Sales Performance by Salesperson.")

# ----------------------------------------
# ✅ 3. Lead Source (Marketing Campaign) vs. Conversion Rate
# ----------------------------------------

if 'marketing_campaign' in df.columns and 'lead_id' in df.columns and 'lead_status' in df.columns:
    total_leads_campaign = df.groupby('marketing_campaign')['lead_id'].nunique()
    converted_leads_campaign = df[df['lead_status'].str.lower() == 'converted'].groupby('marketing_campaign')['lead_id'].nunique()
    conversion_rate_campaign = (converted_leads_campaign / total_leads_campaign) * 100

    # Plot
    plt.figure(figsize=(10, 6))
    plt.bar(conversion_rate_campaign.index, conversion_rate_campaign.values, color='salmon')
    plt.title("Lead Source vs. Conversion Rate")
    plt.xlabel("Marketing Campaign")
    plt.ylabel("Conversion Rate (%)")
    plt.xticks(rotation=45)
    plt.ylim(0, 100)
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig("lead_source_vs_conversion_rate.png", dpi=300)
    plt.show()
else:
    print("❌ Required columns missing for Lead Source vs. Conversion Rate.")
