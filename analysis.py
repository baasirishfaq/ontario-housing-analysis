import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("housing_supply_ontario.csv")

# Clean column names (remove spaces issues)
df.columns = df.columns.str.strip()

# Convert percentage column to numeric
df["Progress % for 2024"] = df["Progress % for 2024"].str.replace("%","").astype(float)

# Preview
print(df.head())

# Summary statistics
print("\nSummary Stats:")
print(df.describe())

# Top 10 municipalities by progress
top10 = df.sort_values("Progress % for 2024", ascending=False).head(10)

plt.figure(figsize=(10,6))
sns.barplot(x="Progress % for 2024", y="Municipality", data=top10)
plt.title("Top 10 Municipalities by Housing Progress (2024)")
plt.xlabel("Progress %")
plt.ylabel("Municipality")
plt.tight_layout()
plt.savefig("top10_progress.png")
plt.show()

# Largest housing targets
top_targets = df.sort_values("Ten-year housing target", ascending=False).head(10)

plt.figure(figsize=(10,6))
sns.barplot(x="Ten-year housing target", y="Municipality", data=top_targets)
plt.title("Top Municipalities by 10-Year Housing Target")
plt.tight_layout()
plt.savefig("largest_targets.png")
plt.show()

# Progress vs target relationship
plt.figure(figsize=(8,6))
sns.scatterplot(
    x="Ten-year housing target",
    y="Total housing progress since 2022",
    data=df
)
plt.title("Housing Progress vs Housing Targets")
plt.tight_layout()
plt.savefig("progress_vs_target.png")
plt.show()

# Housing target status breakdown
plt.figure(figsize=(6,6))
df["Housing target status"].value_counts().plot(kind="pie", autopct="%1.1f%%")
plt.title("Housing Target Status Breakdown")
plt.ylabel("")
plt.tight_layout()
plt.savefig("status_breakdown.png")
plt.show()

# Extra insight
print("\nCities that exceeded 2024 targets:")
print(df[df["Housing target status"] == "Exceeded"]["Municipality"])