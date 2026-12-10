"""
WEBSITE TRAFFIC SOURCES ANALYSIS
A complete beginner-friendly Data Analytics internship project in ONE Python file.

PROJECT GOAL
Analyze where website visitors come from and understand which traffic channels
bring the most visitors, engaged users, conversions, and revenue.

IMPORTANT
This project uses illustrative/sample data created for learning.
It is not real website analytics or actual company data.

REQUIREMENTS
    pip install pandas matplotlib

RUN
    python website_traffic_sources.py

OUTPUTS
    website_traffic_outputs/
        monthly_traffic_trend.png
        sessions_by_source.png
        conversion_rate_by_source.png
        revenue_by_source.png
        device_sessions.png
        traffic_source_summary.csv
        monthly_traffic_summary.csv
        cleaned_website_traffic_data.csv
"""

import os
import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# 1. SAMPLE WEBSITE ANALYTICS DATA
# ============================================================

data = [
    ["2025-01", "Organic Search", "Desktop", 4200, 3100, 180, 54000],
    ["2025-01", "Paid Search", "Mobile", 2800, 1700, 150, 67500],
    ["2025-01", "Social Media", "Mobile", 3500, 1900, 95, 23750],
    ["2025-01", "Direct", "Desktop", 2400, 1900, 130, 52000],
    ["2025-01", "Referral", "Tablet", 900, 650, 42, 16800],

    ["2025-02", "Organic Search", "Desktop", 4500, 3350, 195, 58500],
    ["2025-02", "Paid Search", "Mobile", 3000, 1850, 165, 74250],
    ["2025-02", "Social Media", "Mobile", 3700, 2050, 105, 26250],
    ["2025-02", "Direct", "Desktop", 2550, 2020, 140, 56000],
    ["2025-02", "Referral", "Tablet", 980, 710, 48, 19200],

    ["2025-03", "Organic Search", "Desktop", 4800, 3600, 215, 64500],
    ["2025-03", "Paid Search", "Mobile", 3250, 1980, 180, 81000],
    ["2025-03", "Social Media", "Mobile", 3900, 2150, 112, 28000],
    ["2025-03", "Direct", "Desktop", 2700, 2130, 150, 60000],
    ["2025-03", "Referral", "Tablet", 1050, 760, 52, 20800],

    ["2025-04", "Organic Search", "Desktop", 5100, 3820, 230, 69000],
    ["2025-04", "Paid Search", "Mobile", 3400, 2070, 195, 87750],
    ["2025-04", "Social Media", "Mobile", 4200, 2300, 125, 31250],
    ["2025-04", "Direct", "Desktop", 2850, 2250, 158, 63200],
    ["2025-04", "Referral", "Tablet", 1120, 810, 57, 22800],

    ["2025-05", "Organic Search", "Desktop", 5400, 4050, 250, 75000],
    ["2025-05", "Paid Search", "Mobile", 3600, 2180, 210, 94500],
    ["2025-05", "Social Media", "Mobile", 4500, 2460, 138, 34500],
    ["2025-05", "Direct", "Desktop", 3000, 2370, 170, 68000],
    ["2025-05", "Referral", "Tablet", 1200, 870, 62, 24800],

    ["2025-06", "Organic Search", "Desktop", 5700, 4280, 270, 81000],
    ["2025-06", "Paid Search", "Mobile", 3800, 2300, 225, 101250],
    ["2025-06", "Social Media", "Mobile", 4800, 2620, 150, 37500],
    ["2025-06", "Direct", "Desktop", 3200, 2530, 185, 74000],
    ["2025-06", "Referral", "Tablet", 1280, 930, 68, 27200],

    ["2025-07", "Organic Search", "Desktop", 6000, 4500, 290, 87000],
    ["2025-07", "Paid Search", "Mobile", 4000, 2420, 240, 108000],
    ["2025-07", "Social Media", "Mobile", 5100, 2780, 165, 41250],
    ["2025-07", "Direct", "Desktop", 3400, 2690, 198, 79200],
    ["2025-07", "Referral", "Tablet", 1350, 980, 74, 29600],

    ["2025-08", "Organic Search", "Desktop", 6300, 4720, 310, 93000],
    ["2025-08", "Paid Search", "Mobile", 4200, 2540, 255, 114750],
    ["2025-08", "Social Media", "Mobile", 5400, 2940, 180, 45000],
    ["2025-08", "Direct", "Desktop", 3600, 2850, 210, 84000],
    ["2025-08", "Referral", "Tablet", 1420, 1030, 80, 32000],

    ["2025-09", "Organic Search", "Desktop", 6600, 4950, 330, 99000],
    ["2025-09", "Paid Search", "Mobile", 4400, 2660, 270, 121500],
    ["2025-09", "Social Media", "Mobile", 5700, 3100, 195, 48750],
    ["2025-09", "Direct", "Desktop", 3800, 3010, 225, 90000],
    ["2025-09", "Referral", "Tablet", 1500, 1090, 86, 34400],

    ["2025-10", "Organic Search", "Desktop", 6900, 5170, 350, 105000],
    ["2025-10", "Paid Search", "Mobile", 4600, 2780, 285, 128250],
    ["2025-10", "Social Media", "Mobile", 6000, 3260, 210, 52500],
    ["2025-10", "Direct", "Desktop", 4000, 3170, 240, 96000],
    ["2025-10", "Referral", "Tablet", 1580, 1150, 92, 36800],

    ["2025-11", "Organic Search", "Desktop", 7200, 5400, 370, 111000],
    ["2025-11", "Paid Search", "Mobile", 4800, 2900, 300, 135000],
    ["2025-11", "Social Media", "Mobile", 6300, 3420, 225, 56250],
    ["2025-11", "Direct", "Desktop", 4200, 3330, 255, 102000],
    ["2025-11", "Referral", "Tablet", 1660, 1210, 98, 39200],

    ["2025-12", "Organic Search", "Desktop", 7500, 5620, 390, 117000],
    ["2025-12", "Paid Search", "Mobile", 5000, 3020, 315, 141750],
    ["2025-12", "Social Media", "Mobile", 6600, 3580, 240, 60000],
    ["2025-12", "Direct", "Desktop", 4400, 3490, 270, 108000],
    ["2025-12", "Referral", "Tablet", 1740, 1270, 105, 42000],
]

columns = [
    "Month", "Traffic_Source", "Device",
    "Sessions", "Engaged_Sessions", "Conversions", "Revenue"
]
df = pd.DataFrame(data, columns=columns)


# ============================================================
# 2. DATA CLEANING AND PREPARATION
# ============================================================

df["Month"] = pd.to_datetime(df["Month"], format="%Y-%m")
numeric_columns = ["Sessions", "Engaged_Sessions", "Conversions", "Revenue"]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

df = df.dropna().drop_duplicates().copy()
df = df[df["Sessions"] > 0].copy()

# Calculate useful performance metrics
df["Conversion_Rate"] = (df["Conversions"] / df["Sessions"]) * 100
df["Engagement_Rate"] = (df["Engaged_Sessions"] / df["Sessions"]) * 100

output_folder = "website_traffic_outputs"
os.makedirs(output_folder, exist_ok=True)


# ============================================================
# 3. OVERALL WEBSITE PERFORMANCE
# ============================================================

total_sessions = df["Sessions"].sum()
total_engaged_sessions = df["Engaged_Sessions"].sum()
total_conversions = df["Conversions"].sum()
total_revenue = df["Revenue"].sum()

overall_conversion_rate = (total_conversions / total_sessions) * 100
overall_engagement_rate = (total_engaged_sessions / total_sessions) * 100

print("\n" + "=" * 62)
print("              WEBSITE TRAFFIC ANALYSIS REPORT")
print("=" * 62)
print(f"Total Website Sessions : {total_sessions:,.0f}")
print(f"Engaged Sessions       : {total_engaged_sessions:,.0f}")
print(f"Total Conversions      : {total_conversions:,.0f}")
print(f"Total Revenue          : Rs. {total_revenue:,.2f}")
print(f"Conversion Rate        : {overall_conversion_rate:.2f}%")
print(f"Engagement Rate        : {overall_engagement_rate:.2f}%")


# ============================================================
# 4. TRAFFIC SOURCE PERFORMANCE
# ============================================================

source_summary = df.groupby("Traffic_Source").agg(
    Sessions=("Sessions", "sum"),
    Engaged_Sessions=("Engaged_Sessions", "sum"),
    Conversions=("Conversions", "sum"),
    Revenue=("Revenue", "sum")
)

source_summary["Conversion_Rate"] = (
    source_summary["Conversions"] / source_summary["Sessions"] * 100
)
source_summary["Engagement_Rate"] = (
    source_summary["Engaged_Sessions"] / source_summary["Sessions"] * 100
)
source_summary = source_summary.sort_values("Sessions", ascending=False)

print("\nTRAFFIC SOURCE PERFORMANCE:")
print(source_summary.round(2).to_string())


# ============================================================
# 5. MONTHLY WEBSITE TRAFFIC TREND
# ============================================================

monthly_summary = df.groupby("Month").agg(
    Sessions=("Sessions", "sum"),
    Conversions=("Conversions", "sum"),
    Revenue=("Revenue", "sum")
).reset_index()

monthly_summary["Month_Label"] = monthly_summary["Month"].dt.strftime("%b")

plt.figure(figsize=(11, 5))
plt.plot(
    monthly_summary["Month_Label"],
    monthly_summary["Sessions"],
    marker="o",
    linewidth=2
)
plt.title("Monthly Website Traffic Trend - 2025")
plt.xlabel("Month")
plt.ylabel("Website Sessions")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "monthly_traffic_trend.png"), dpi=300)
plt.close()


# ============================================================
# 6. SESSIONS BY TRAFFIC SOURCE
# ============================================================

sessions_by_source = source_summary["Sessions"].sort_values(ascending=False)

plt.figure(figsize=(9, 5))
sessions_by_source.plot(kind="bar")
plt.title("Website Sessions by Traffic Source")
plt.xlabel("Traffic Source")
plt.ylabel("Total Sessions")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "sessions_by_source.png"), dpi=300)
plt.close()


# ============================================================
# 7. CONVERSION RATE BY TRAFFIC SOURCE
# ============================================================

conversion_by_source = source_summary["Conversion_Rate"].sort_values(
    ascending=False
)

plt.figure(figsize=(9, 5))
conversion_by_source.plot(kind="bar")
plt.title("Conversion Rate by Traffic Source")
plt.xlabel("Traffic Source")
plt.ylabel("Conversion Rate (%)")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "conversion_rate_by_source.png"), dpi=300)
plt.close()


# ============================================================
# 8. REVENUE BY TRAFFIC SOURCE
# ============================================================

revenue_by_source = source_summary["Revenue"].sort_values(ascending=False)

plt.figure(figsize=(9, 5))
revenue_by_source.plot(kind="bar")
plt.title("Revenue by Traffic Source")
plt.xlabel("Traffic Source")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=25, ha="right")
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "revenue_by_source.png"), dpi=300)
plt.close()


# ============================================================
# 9. DEVICE-WISE TRAFFIC ANALYSIS
# ============================================================

device_summary = df.groupby("Device")["Sessions"].sum().sort_values(
    ascending=False
)

plt.figure(figsize=(7, 5))
device_summary.plot(kind="bar")
plt.title("Website Sessions by Device")
plt.xlabel("Device")
plt.ylabel("Total Sessions")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(os.path.join(output_folder, "device_sessions.png"), dpi=300)
plt.close()


# ============================================================
# 10. BUSINESS INSIGHTS
# ============================================================

best_traffic_source = source_summary["Sessions"].idxmax()
best_conversion_source = source_summary["Conversion_Rate"].idxmax()
best_revenue_source = source_summary["Revenue"].idxmax()
best_month_row = monthly_summary.loc[monthly_summary["Sessions"].idxmax()]
best_device = device_summary.idxmax()

print("\n" + "=" * 62)
print("                    BUSINESS INSIGHTS")
print("=" * 62)
print(f"1. Highest traffic source       : {best_traffic_source}")
print(f"2. Highest conversion rate      : {best_conversion_source}")
print(f"3. Highest revenue source       : {best_revenue_source}")
print(
    f"4. Highest traffic month        : "
    f"{best_month_row['Month_Label']} ({best_month_row['Sessions']:,.0f} sessions)"
)
print(f"5. Most used device             : {best_device}")
print(
    "6. Traffic source comparison helps identify "
    "which channels attract visitors."
)
print(
    "7. Conversion rate helps compare how effectively "
    "each channel generates conversions."
)


# ============================================================
# 11. EXPORT CLEANED DATA AND SUMMARY REPORTS
# ============================================================

df.to_csv(
    os.path.join(output_folder, "cleaned_website_traffic_data.csv"),
    index=False
)

source_summary.reset_index().to_csv(
    os.path.join(output_folder, "traffic_source_summary.csv"),
    index=False
)

monthly_summary.to_csv(
    os.path.join(output_folder, "monthly_traffic_summary.csv"),
    index=False
)

device_summary.rename("Sessions").reset_index().to_csv(
    os.path.join(output_folder, "device_summary.csv"),
    index=False
)


# ============================================================
# 12. PROJECT COMPLETION MESSAGE
# ============================================================

print("\n" + "=" * 62)
print("PROJECT COMPLETED SUCCESSFULLY!")
print(f"All charts and CSV reports are saved in: {output_folder}")
print("Open the output folder to view your charts and reports.")
print("=" * 62)
