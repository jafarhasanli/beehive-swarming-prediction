import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold, cross_validate

# Load the data
data = pd.read_csv('hive_features.csv')

# Check class distribution in the target
print("Check class distribution in the target")
print(data['SwarmingEvent'].value_counts())

# Separate features (X) and target label (y)
X = data.drop(columns=['SwarmingEvent', 'file_name', 'hive'])
y = data['SwarmingEvent']

# Normalize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Initialize the RandomForest model
model = RandomForestClassifier(random_state=42)

# Define Stratified K-Folds
stratified_kfold = StratifiedKFold(n_splits=5)

# Cross-validate with stratified folds
cv_results = cross_validate(
    model, X_scaled, y, cv=stratified_kfold, scoring=['accuracy', 'precision', 'recall', 'f1']
)

# Output the results
print("Cross-Validation Results:")
print(f"Accuracy: {cv_results['test_accuracy'].mean():.2f} ± {cv_results['test_accuracy'].std():.2f}")
print(f"Precision: {cv_results['test_precision'].mean():.2f} ± {cv_results['test_precision'].std():.2f}")
print(f"Recall: {cv_results['test_recall'].mean():.2f} ± {cv_results['test_recall'].std():.2f}")
print(f"F1 Score: {cv_results['test_f1'].mean():.2f} ± {cv_results['test_f1'].std():.2f}")
