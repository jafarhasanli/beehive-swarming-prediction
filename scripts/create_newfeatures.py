import pandas as pd

# Paths
input_csv_path = "/home/jafar/Desktop/Data_science_lab2/data/hive_features_with_audio_features.csv"
output_csv_path = "/home/jafar/Desktop/Data_science_lab2/data/new_features.csv"

# Load the existing features file
data = pd.read_csv(input_csv_path)

# Select the required top features and metadata columns
top_features = [
    'mfcc_5_mean', 'mfcc_8_mean', 'spectral_bandwidth_mean', 
    'rms_mean', 'mfcc_6_mean', 'mfcc_3_mean'
]
metadata = ['file_name', 'hive']
columns_to_keep = metadata + top_features

# Filter data (you can modify this to include specific rows or conditions)
# For now, we'll include all rows as an example.
filtered_data = data[columns_to_keep]

# Save as new_features.csv
filtered_data.to_csv(output_csv_path, index=False)

print(f"New features file created at {output_csv_path}")
