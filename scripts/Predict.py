import pandas as pd
import joblib
from sklearn.preprocessing import StandardScaler

# Load the retrained model and scaler
model = joblib.load("/home/jafar/Desktop/Data_science_lab2/models/retrained_random_forest_regressor.joblib")
scaler = joblib.load("/home/jafar/Desktop/Data_science_lab2/models/retrained_scaler.joblib")

# Path to the new data and output predictions
new_data_path = "/home/jafar/Desktop/Data_science_lab2/data/new_features.csv"  # Replace with your new data file
output_predictions_path = "/home/jafar/Desktop/Data_science_lab2/data/predictions.csv"

# Load new data
new_data = pd.read_csv(new_data_path)

# Keep track of file names
file_names = new_data['file_name']  # Assuming 'file_name' column exists in the new data
hive_ids = new_data['hive']        # Assuming 'hive' column exists in the new data

# Select the same top features used for the retrained model
top_features = [
    'mfcc_5_mean', 'mfcc_8_mean', 'spectral_bandwidth_mean', 
    'rms_mean', 'mfcc_6_mean', 'mfcc_3_mean'
]
X_new = new_data[top_features]

# Scale the new data
X_new_scaled = scaler.transform(X_new)

# Make predictions
predictions = model.predict(X_new_scaled)

# Save predictions to a CSV
output = pd.DataFrame({
    'file_name': file_names,
    'hive': hive_ids,
    'predicted_days_till_swarming': predictions
})
output.to_csv(output_predictions_path, index=False)

print(f"Predictions saved to {output_predictions_path}")
