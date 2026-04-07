import pandas as pd
import matplotlib.pyplot as plt

# Load predictions
predictions_path = "/home/jafar/Desktop/Data_science_lab2/data/predictions.csv"
predictions = pd.read_csv(predictions_path)

# Group by hive and sort by file_name (assumes chronological order in file names)
hives = predictions['hive'].unique()

for hive in hives:
    hive_data = predictions[predictions['hive'] == hive].sort_values('file_name')
    
    # Plot predictions
    plt.figure(figsize=(10, 6))
    plt.plot(hive_data['file_name'], hive_data['predicted_days_till_swarming'], marker='o', label='Predictions')
    plt.xticks(rotation=90, fontsize=8)
    plt.xlabel('File Name')
    plt.ylabel('Predicted Days Till Swarming')
    plt.title(f'Predicted Days Till Swarming for {hive}')
    plt.legend()
    plt.tight_layout()
    
    # Save plot
    plot_path = f"/home/jafar/Desktop/Data_science_lab2/plots/{hive}_predictions.png"
    plt.savefig(plot_path)
    print(f"Plot saved for {hive} at {plot_path}")
    plt.show()
