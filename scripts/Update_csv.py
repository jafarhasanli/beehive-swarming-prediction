import pandas as pd
import os
import re

# Swarming dates for each hive
swarming_dates = {
    'hive_24': '2020-04-23',
    'hive_33': '2020-05-04',
    'hive_15': '2020-05-08'
}

# Define the 4-week threshold
threshold_days = 28  # 4 weeks = 28 days

# Directories for WAV files
wav_directories = {
    "hive_15": "/home/jafar/Desktop/Data_science_lab2/sounds/converted_audio_15",
    "hive_24": "/home/jafar/Desktop/Data_science_lab2/sounds/converted_audio_24",
    "hive_33": "/home/jafar/Desktop/Data_science_lab2/sounds/converted_audio_33"
}

# Output CSV file path
output_csv = "/home/jafar/Desktop/Data_science_lab2/data/hive_features_with_labels.csv"

# Create a list to store labeled data
labeled_data = []

# Regular expression to extract the date from the filename
date_pattern = re.compile(r"(\d{6})")

# Iterate through each directory and process files
for hive, directory in wav_directories.items():
    print(f"Processing files for {hive} in {directory}")
    for file_name in os.listdir(directory):
        if file_name.endswith(".wav"):
            # Extract the date from the filename
            match = date_pattern.search(file_name)
            if match:
                file_date_str = match.group(1)  # Extract YYMMDD
                try:
                    # Convert to datetime
                    file_date = pd.to_datetime(file_date_str, format='%y%m%d')
                    swarming_date = pd.to_datetime(swarming_dates[hive])

                    # Calculate time till swarming
                    days_till_swarming = (swarming_date - file_date).days

                    # Only include data within 4 weeks before the swarming event
                    if 0 <= days_till_swarming <= threshold_days:
                        labeled_data.append({
                            "file_name": file_name,
                            "hive": hive,
                            "days_till_swarming": days_till_swarming
                        })
                except Exception as e:
                    print(f"Error processing file {file_name}: {e}")
            else:
                print(f"Filename format not recognized: {file_name}")

# Convert the labeled data to a DataFrame
df = pd.DataFrame(labeled_data)

# Save the labeled data to a CSV file
os.makedirs(os.path.dirname(output_csv), exist_ok=True)
df.to_csv(output_csv, index=False)

print(f"Labeled data saved to {output_csv}")
