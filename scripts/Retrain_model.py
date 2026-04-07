import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import joblib

# Path to the CSV file with extracted features
input_csv_path = "/home/jafar/Desktop/Data_science_lab2/data/hive_features_with_audio_features.csv"

# Load the data
data = pd.read_csv(input_csv_path)

# Select top features (based on the importance plot)
top_features = [
    'mfcc_5_mean', 'mfcc_8_mean', 'spectral_bandwidth_mean', 
    'rms_mean', 'mfcc_6_mean', 'mfcc_3_mean'
]

# Prepare the data
X = data[top_features]
y = data['days_till_swarming']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Normalize the features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train a Random Forest Regressor
model = RandomForestRegressor(random_state=42, n_estimators=100, max_depth=None)
model.fit(X_train_scaled, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test_scaled)

# Evaluate the model
mae = mean_absolute_error(y_test, y_pred)
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("Retrained Model Evaluation:")
print(f"Mean Absolute Error (MAE): {mae:.2f}")
print(f"Mean Squared Error (MSE): {mse:.2f}")
print(f"R² Score: {r2:.2f}")

# Save the retrained model and scaler
joblib.dump(model, "/home/jafar/Desktop/Data_science_lab2/models/retrained_random_forest_regressor.joblib")
joblib.dump(scaler, "/home/jafar/Desktop/Data_science_lab2/models/retrained_scaler.joblib")

print("Retrained model and scaler saved.")
