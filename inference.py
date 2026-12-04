
import pandas as pd
import joblib
import os

# Configure input and output paths
input_path = os.getenv(
    "INPUT_PATH", "test/input/cicd_build_test_data.csv"
)

output_path = os.getenv(
    "OUTPUT_PATH", "test/output/predictions.csv"
)

# Load trained model
model = joblib.load("model.pkl")

# Read test dataset
data = pd.read_csv(input_path)

# Extract input features
features = data.drop(
    columns=["build_id", "build_status"],
    errors="ignore"
)

# Generate predictions
predictions = model.predict(features)

# Prepare prediction results
results = pd.DataFrame({
    "build_id": data["build_id"],
    "predicted_build_status": predictions
})

# Create output directory
os.makedirs(os.path.dirname(output_path), exist_ok=True)

# Save predictions
results.to_csv(output_path, index=False)

print("Model loaded successfully!")
print("Total test records:", len(data))
print("Predictions generated:", len(predictions))
print("Results saved to:", output_path)

print("\nSample Predictions:")
print(results.head(10).to_string(index=False))
