import pandas as pd
import numpy as np

np.random.seed(42)

n = 1000

df = pd.DataFrame({
    "fuel_demand": np.random.randint(200, 600, n),
    "fuel_supply": np.random.randint(200, 650, n),
    "fuel_produced": np.random.randint(250, 700, n),

    "electricity_demand": np.random.randint(500, 1500, n),
    "electricity_supply": np.random.randint(500, 1600, n),
    "electricity_produced": np.random.randint(600, 1700, n),

    "gas_demand": np.random.randint(300, 900, n),
    "gas_supply": np.random.randint(300, 1000, n),
    "gas_produced": np.random.randint(350, 1100, n),
})

df["risk_score"] = (
    (df["fuel_supply"] < df["fuel_demand"]).astype(int) +
    (df["electricity_supply"] < df["electricity_demand"]).astype(int) +
    (df["gas_supply"] < df["gas_demand"]).astype(int)
)

df.to_csv("smart_resource_dataset.csv", index=False)

print("Dataset created successfully!")