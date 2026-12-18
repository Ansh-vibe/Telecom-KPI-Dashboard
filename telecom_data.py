import pandas as pd
import random

random.seed(42)  # reproducible synthetic dataset

# Step 1: Define regions and technologies
regions = ["North", "South", "East", "West"]
technologies = ["4G LTE", "5G NR"]

data = []

# Step 2: Generate 500 rows
for i in range(500):
    data.append({
        "Date": f"2026-08-{random.randint(1,28):02d}",
        "Region": random.choice(regions),
        "Site_ID": f"SITE-{random.randint(1,100):03d}",
        "Technology": random.choice(technologies),
        "Latency_ms": round(random.uniform(10,80),2),
        "Throughput_Mbps": round(random.uniform(10,150),2),
        "Packet_Loss_Percent": round(random.uniform(0,3),2),
        "Availability_Percent": round(random.uniform(97,100),2),
        "Call_Drop_Rate_Percent": round(random.uniform(0,4),2),
        "Traffic_GB": round(random.uniform(50,1000),2)
    })

df = pd.DataFrame(data)

# Step 3: Add intentional bad sites (simulate degradation)
df.loc[0:10, "Latency_ms"] = 180
df.loc[0:10, "Packet_Loss_Percent"] = 7
df.loc[0:10, "Call_Drop_Rate_Percent"] = 8
df.loc[0:10, "Availability_Percent"] = 92

# Step 4: Save dataset
df.to_csv("telecom_kpi_data.csv", index=False)

print(df.head())

# Step 5: Define KPI status rules
def get_status(row):
    if (
        row["Latency_ms"] > 100
        or row["Packet_Loss_Percent"] > 5
        or row["Call_Drop_Rate_Percent"] > 5
        or row["Availability_Percent"] < 95
    ):
        return "Critical"

    elif (
        row["Latency_ms"] > 70
        or row["Packet_Loss_Percent"] > 2
        or row["Call_Drop_Rate_Percent"] > 3
        or row["Availability_Percent"] < 98
    ):
        return "Warning"

    return "Normal"

# Step 6: Apply KPI status
df["KPI_Status"] = df.apply(get_status, axis=1)

# Step 7: Save updated dataset
df.to_csv("telecom_kpi_data.csv", index=False)

print(df.head())

# Step 8: KPI summary counts
status_counts = df["KPI_Status"].value_counts()
print("\nKPI STATUS SUMMARY")
print(status_counts)

# Step 9: KPI averages
print("\nAVERAGE KPIs")
print("Latency:", round(df["Latency_ms"].mean(), 2), "ms")
print("Throughput:", round(df["Throughput_Mbps"].mean(), 2), "Mbps")
print("Packet Loss:", round(df["Packet_Loss_Percent"].mean(), 2), "%")
print("Availability:", round(df["Availability_Percent"].mean(), 2), "%")
print("Call Drop Rate:", round(df["Call_Drop_Rate_Percent"].mean(), 2), "%")
