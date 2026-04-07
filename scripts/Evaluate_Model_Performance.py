import pandas as pd
from sklearn.metrics import confusion_matrix, classification_report
from sklearn.preprocessing import StandardScaler
import joblib
import seaborn as sns
import matplotlib.pyplot as plt

# Load the data and model
data = pd.read_csv('hive_features.csv')
model = joblib.load('random_forest_model.joblib')

# Separate features (X) and target label (y)
X = data.drop(columns=['SwarmingEvent', 'file_name', 'hive'])
y = data['SwarmingEvent']

# Use the same scaler as in the training phase
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Split into train and validation sets
# We recreate the split with the same random state to keep it consistent
from sklearn.model_selection import train_test_split
_, X_val, _, y_val = train_test_split(X_scaled, y, test_size=0.3, random_state=42)

# Predict on validation set
y_pred = model.predict(X_val)

# Evaluate the model
print("Classification Report:")
print(classification_report(y_val, y_pred))

# Confusion Matrix
cm = confusion_matrix(y_val, y_pred)
plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=['No Swarm', 'Swarm'], yticklabels=['No Swarm', 'Swarm'])
plt.xlabel('Predicted')
plt.ylabel('Actual')
plt.title('Confusion Matrix')
plt.show()
