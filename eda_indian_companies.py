import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

# Step 1: Load the custom dataset
try:
    df = pd.read_csv("Top_Indian_Companies_Dataset.csv")
    print("--- Dataset Loaded Successfully ---")
except FileNotFoundError:
    print("Error: 'Top_Indian_Companies_Dataset.csv' not found.")
    exit()

# Step 2: Data Cleaning & Processing
if "Revenue (USD Billions)" in df.columns:
    df["Revenue (USD Billions)"] = (
        df["Revenue (USD Billions)"]
        .astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    df["Revenue (USD Billions)"] = pd.to_numeric(df["Revenue (USD Billions)"], errors='coerce')

# Cleaning the 'Industry' column to avoid heavy overlap text
# Grabbing only the primary industry category
df["Industry"] = df["Industry"].apply(lambda x: str(x).split(",")[0].split("(")[0].strip() if pd.notnull(x) else "Other")

# Keeping only the top 8 industries for a super clean visualization
industry_counts = df["Industry"].value_counts().head(8)
df_filtered = df[df["Industry"].isin(industry_counts.index)]

print("\n--- Top Industry Sectors in India ---")
print(industry_counts)

# Step 3: Clean & Professional Visualization
sns.set_theme(style="whitegrid")

# Creating a sharp, properly proportioned figure
plt.figure(figsize=(11, 6))

# Plotting with explicit x/y definition to prevent Seaborn warnings
sns.countplot(
    data=df_filtered, 
    y="Industry", 
    hue="Industry",
    order=industry_counts.index, 
    palette="viridis",
    legend=False
)

# Customizing titles and adjusting margins to prevent text overlapping
plt.title("Top Industry Sectors Among Largest Indian Companies", fontsize=15, fontweight='bold', pad=15)
plt.xlabel("Number of Companies in Top Tier", fontsize=12)
plt.ylabel("Industry Sector", fontsize=12)

# Adjust layout automatically so labels don't get cut off
plt.tight_layout()

# Overwrite the old cluttered plot with our beautiful clean one
plt.savefig("industry_distribution_plot.png", dpi=300)
print("\nSuccess! Overlap fixed. Beautiful 'industry_distribution_plot.png' generated.")