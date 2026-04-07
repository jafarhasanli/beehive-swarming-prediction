#!/bin/bash

# # Create an output directory
# output_dir="converted_audio"
# mkdir -p "$output_dir"

# # Loop through all the .wav files in the specified directory
# for wav_file in 2020.04.09_time_corrected/*/*15.wav; do
#     output_file="${output_dir}/$(basename "$wav_file" .wav)_converted.wav"
    
#     # Resample to 8 kHz, and trim/pad to 8.2 seconds
#     ffmpeg -i "$wav_file" -ar 8000 -af "apad=pad_dur=8.2" -t 8.2 "$output_file"
# done




#!/bin/bash

# Create an output directory for converted files
output_dir="/home/jafar/Desktop/Data_science_lab2/sounds/converted_audio"
mkdir -p "$output_dir"

# List of directories containing PCM files
directories=(
    "/home/jafar/Desktop/Data_science_lab2/sounds/2020.02.07_MR_Corrected"
    "/home/jafar/Desktop/Data_science_lab2/sounds/2020.03.08_MR_Corrected"
    "/home/jafar/Desktop/Data_science_lab2/sounds/2020.04.09"
    "/home/jafar/Desktop/Data_science_lab2/sounds/2020.04.09_MR_Corrected"
    "/home/jafar/Desktop/Data_science_lab2/sounds/2020.05.02_M2_time_corrected"
    "/home/jafar/Desktop/Data_science_lab2/sounds/2020.05.24_M1_time_corrected"
    "/home/jafar/Desktop/Data_science_lab2/sounds/2020.05.24_M2_time_corrected"
    "/home/jafar/Desktop/Data_science_lab2/sounds/2020.06.20_M1_time_corrected"
    "/home/jafar/Desktop/Data_science_lab2/sounds/2020.06.20_M2_time_corrected"
    "/home/jafar/Desktop/Data_science_lab2/sounds/2020.07.26_M2_time_corrected"
    "/home/jafar/Desktop/Data_science_lab2/sounds/m1"
)

# Loop through each directory
for dir in "${directories[@]}"; do
    echo "Processing directory: $dir"
    for pcm_file in "$dir"/*/*24.pcm; do
        if [[ -f "$pcm_file" ]]; then
            output_file="${output_dir}/$(basename "$pcm_file" .pcm).wav"
            # Convert PCM to WAV with required settings
            ffmpeg -f s16le -ar 8000 -ac 1 -i "$pcm_file" "$output_file"
            echo "Converted: $pcm_file -> $output_file"
        fi
    done
done