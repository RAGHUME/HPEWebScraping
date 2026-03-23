import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")  # non-interactive backend

# ========================================
# Load Data
# ========================================
df = pd.read_csv("wireless_full_data.csv")

print("=" * 50)
print("HPE Airheads Wireless Access - Data Analysis")
print("=" * 50)
print(f"\nTotal discussions: {len(df)}")
print(f"Columns: {list(df.columns)}")
print("\n--- Sample Data ---")
print(df.head())

# ========================================
# 1. Basic Stats
# ========================================
print("\n" + "=" * 50)
print("1. BASIC STATS")
print("=" * 50)
df["replies"] = pd.to_numeric(df["replies"], errors="coerce").fillna(0).astype(int)
print(f"Total replies across all discussions : {df['replies'].sum()}")
print(f"Average replies per discussion       : {df['replies'].mean():.1f}")
print(f"Most replied discussion              : {df.loc[df['replies'].idxmax(), 'title'][:60]}")
print(f"Max replies                          : {df['replies'].max()}")

# ========================================
# 2. Most Active Authors
# ========================================
print("\n" + "=" * 50)
print("2. MOST ACTIVE AUTHORS")
print("=" * 50)
print(df["author"].value_counts().head(10))

# ========================================
# 3. Most Discussed Topics
# ========================================
print("\n" + "=" * 50)
print("3. TOP DISCUSSIONS BY REPLIES")
print("=" * 50)
top = df.sort_values("replies", ascending=False)[["title", "author", "replies"]].head(10)
print(top.to_string(index=False))

# ========================================
# 4. Posts Over Time
# ========================================
print("\n" + "=" * 50)
print("4. POSTS OVER TIME")
print("=" * 50)
df["date_parsed"] = pd.to_datetime(df["date"], errors="coerce")
df["year"] = df["date_parsed"].dt.year
year_counts = df["year"].value_counts().sort_index().dropna()
print(year_counts)

# ========================================
# 5. Save Plots
# ========================================
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("HPE Airheads - Wireless Access Forum Analysis", fontsize=16, fontweight="bold")

# Plot 1: Top authors
ax1 = axes[0, 0]
author_counts = df["author"].value_counts().head(8)
author_counts.plot(kind="barh", ax=ax1, color="steelblue")
ax1.set_title("Most Active Authors")
ax1.set_xlabel("Number of Posts")
ax1.invert_yaxis()

# Plot 2: Replies distribution
ax2 = axes[0, 1]
df["replies"].plot(kind="hist", ax=ax2, bins=10, color="coral", edgecolor="black")
ax2.set_title("Distribution of Replies")
ax2.set_xlabel("Number of Replies")
ax2.set_ylabel("Count")

# Plot 3: Posts by year
ax3 = axes[1, 0]
if not year_counts.empty:
    year_counts.plot(kind="bar", ax=ax3, color="mediumseagreen", edgecolor="black")
    ax3.set_title("Discussions by Year")
    ax3.set_xlabel("Year")
    ax3.set_ylabel("Count")
    ax3.tick_params(axis="x", rotation=45)

# Plot 4: Top discussions by replies
ax4 = axes[1, 1]
top5 = df.sort_values("replies", ascending=False).head(5)
short_titles = [t[:30] + "..." if len(t) > 30 else t for t in top5["title"]]
ax4.barh(short_titles, top5["replies"], color="mediumpurple")
ax4.set_title("Top 5 Discussions by Replies")
ax4.set_xlabel("Replies")
ax4.invert_yaxis()

plt.tight_layout()
plt.savefig("wireless_analysis.png", dpi=150, bbox_inches="tight")
print("\n✅ Analysis chart saved to wireless_analysis.png!")
print("✅ Open wireless_analysis.png to see the charts!")