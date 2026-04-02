import pandas as pd
from feature_extraction import extract_features
from monitoring import monitor

# Load captured data
df = pd.read_csv("traffic.csv", sep="\t", names=["src_ip", "dst_ip", "time"])
df = df.dropna()

# Extract features
rate = extract_features(df)

# Monitor traffic
alerts = monitor(rate)

# Save outputs
rate.to_csv("rate_features.csv", index=False)
alerts.to_csv("alerts.csv", index=False)

print("Pipeline executed successfully!")
print(alerts.head())

if alerts.empty:
    print("✅ No abnormal traffic detected")
else:
    print("⚠️ High traffic detected (potential anomaly)")
    print(alerts.head())