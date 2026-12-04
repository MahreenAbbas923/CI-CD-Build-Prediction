
import pandas as pd
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

# Load training dataset
data = pd.read_csv("dataset/cicd_build_training_dataset.csv")

# Separate features and target
X = data.drop(columns=["build_id", "build_status"])
y = data["build_status"]

# Split dataset into training and validation sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Train Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("Model trained successfully!")
print("Total records:", len(data))
print("Training records:", len(X_train))
print("Validation records:", len(X_test))
print(f"Model Accuracy: {accuracy_score(y_test, predictions):.2%}")
print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

# Save trained model
joblib.dump(model, "model.pkl")

print("Model saved successfully as model.pkl")
