import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

# Load the data
data = pd.read_csv('hive_features.csv')

# Check the columns to ensure you are selecting all relevant numerical ones for the features
print("Columns in dataset:", data.columns)

# Separate features (X) and target label (y)
# Drop columns that are not features, keeping 'SwarmingEvent' as the target
X = data.drop(columns=['file_name', 'hive', 'SwarmingEvent'])  
y = data['SwarmingEvent']

# Split the data into training and validation sets with stratification for balance
X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.3, stratify=y, random_state=42
)

# Normalize the features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_val_scaled = scaler.transform(X_val)

# Train the RandomForestClassifier
model = RandomForestClassifier(random_state=42, class_weight="balanced")  # Class balancing
model.fit(X_train_scaled, y_train)

# Make predictions
y_pred = model.predict(X_val_scaled)

# Evaluate the model
accuracy = accuracy_score(y_val, y_pred)
print(f'Accuracy: {accuracy:.2f}')
print("Classification Report:\n", classification_report(y_val, y_pred))

# Optional: Save the model for future use
joblib.dump(model, 'random_forest_model.joblib')

print("Model training and evaluation completed.")
