import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# ---------------- LOAD UPDATED DATASET ----------------
df = pd.read_csv("smart_resource_dataset.csv")

print("✅ Dataset loaded successfully")
print("Shape:", df.shape)

# ---------------- FEATURES ----------------
X = df[[
    "fuel_demand",
    "fuel_supply",
    "fuel_produced",

    "electricity_demand",
    "electricity_supply",
    "electricity_produced",

    "gas_demand",
    "gas_supply",
    "gas_produced"
]]

# ---------------- TARGET ----------------
y = df["risk_score"]

# ---------------- TRAIN MODEL ----------------
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

print("🤖 Training model...")

model.fit(X, y)

print("✅ Model training completed")

# ---------------- SAVE MODEL ----------------
pickle.dump(model, open("model.pkl", "wb"))

print("💾 model.pkl created successfully")