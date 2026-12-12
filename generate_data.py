import pandas as pd
import numpy as np

# Synthetic demonstration data only; not real network captures.
np.random.seed(42)
n = 1000

normal = pd.DataFrame({
    "packet_count": np.random.randint(10, 100, n),
    "packet_rate": np.random.uniform(1, 20, n),
    "byte_rate": np.random.uniform(100, 5000, n),
    "flow_duration": np.random.uniform(2, 60, n),
    "protocol": np.random.choice([6, 17, 1], n),
    "label": 0
})

suspicious = pd.DataFrame({
    "packet_count": np.random.randint(150, 500, n),
    "packet_rate": np.random.uniform(50, 200, n),
    "byte_rate": np.random.uniform(5000, 30000, n),
    "flow_duration": np.random.uniform(0.1, 5, n),
    "protocol": np.random.choice([6, 17, 1], n),
    "label": 1
})

data = pd.concat([normal, suspicious], ignore_index=True)
data = data.sample(frac=1, random_state=42).reset_index(drop=True)
data.to_csv("traffic_data.csv", index=False)

print("Synthetic demonstration dataset created: traffic_data.csv")
print("Rows:", len(data))
print(data.head())
