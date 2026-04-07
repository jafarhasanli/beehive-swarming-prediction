import os
import librosa
import numpy as np
import pandas as pd

# Path to the labeled CSV file and output CSV file
labeled_csv_path = "/home/jafar/Desktop/Data_science_lab2/data/hive_features_with_labels.csv"
output_csv_path = "/home/jafar/Desktop/Data_science_lab2/data/hive_features_with_audio_features.csv"

# Function to extract features from a WAV file
def extract_features(file_path):
    y, sr = librosa.load(file_path, sr=None)  # Load audio file
    
    # Extract existing features
    features = {
        'spectral_centroid_mean': np.mean(librosa.feature.spectral_centroid(y=y, sr=sr)),
        'spectral_bandwidth_mean': np.mean(librosa.feature.spectral_bandwidth(y=y, sr=sr)),
        'spectral_rolloff_mean': np.mean(librosa.feature.spectral_rolloff(y=y, sr=sr)),
        'zero_crossing_rate_mean': np.mean(librosa.feature.zero_crossing_rate(y=y)),
        'rms_mean': np.mean(librosa.feature.rms(y=y))
    }
    
    # Add MFCC as the base feature
    mfccs = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    mfcc_means = [np.mean(mfcc) for mfcc in mfccs]  # Compute the mean for each MFCC coefficient
    
    # Add each MFCC to the features dictionary
    for i, mfcc_mean in enumerate(mfcc_means, start=1):
        features[f'mfcc_{i}_mean'] = mfcc_mean
    
    return features

# Load the labeled data
labeled_data = pd.read_csv(labeled_csv_path)

# Prepare to store results
feature_data = []

# Extract features for each WAV file listed in the labeled CSV
for index, row in labeled_data.iterrows():
    file_name = row['file_name']
    hive = row['hive']
    days_till_swarming = row['days_till_swarming']

    # Determine the directory for the hive
    hive_directory = f"/home/jafar/Desktop/Data_science_lab2/sounds/converted_audio_{hive.split('_')[1]}"
    file_path = os.path.join(hive_directory, file_name)
    
    if os.path.exists(file_path):
        try:
            # Extract audio features
            features = extract_features(file_path)
            # Add metadata
            features['file_name'] = file_name
            features['hive'] = hive
            features['days_till_swarming'] = days_till_swarming
            feature_data.append(features)
        except Exception as e:
            print(f"Error processing file {file_name}: {e}")
    else:
        print(f"File not found: {file_path}")

# Convert to a DataFrame and save as CSV
df = pd.DataFrame(feature_data)
df.to_csv(output_csv_path, index=False)

print(f"Feature extraction complete. Results saved to {output_csv_path}")
