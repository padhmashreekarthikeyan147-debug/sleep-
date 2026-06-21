import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
df = pd.read_csv("sleep_dataset.csv")

print(df.head())

# Features
X = df.drop("quality", axis=1)

# Target
y = df["quality"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Create model
model = RandomForestClassifier(random_state=42)

# Train model
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "sleep_model.pkl")

print("Model trained successfully.")