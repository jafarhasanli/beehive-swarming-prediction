#!/bin/bash

# Create an output directory
output_dir="converted_audio"
mkdir -p "$output_dir"

# List of specific .wav files to convert
wav_files=(
    "2020.05.24_M2_time_corrected/200503-011509_/__200503-011509-15.wav"
    "2020.05.24_M2_time_corrected/200503-131921_/__200503-131921-15.wav"
    "2020.05.24_M2_time_corrected/200503-133031_/__200503-133031-15.wav"
    "2020.05.24_M2_time_corrected/200503-153306_/__200503-153306-15.wav"
    "2020.05.24_M2_time_corrected/200504-075300_/__200504-075300-15.wav"
    "2020.05.24_M2_time_corrected/200504-155310_/__200504-155310-15.wav"
    "2020.05.24_M2_time_corrected/200504-204419_/__200504-204419-15.wav"
    "2020.05.24_M2_time_corrected/200504-221346_/__200504-221346-15.wav"
    "2020.05.24_M2_time_corrected/200505-010117_/__200505-010117-15.wav"
    "2020.05.24_M2_time_corrected/200505-015657_/__200505-015657-15.wav"
    "2020.05.24_M2_time_corrected/200505-115847_/__200505-115847-15.wav"
    "2020.05.24_M2_time_corrected/200505-143544_/__200505-143544-15.wav"
    "2020.05.24_M2_time_corrected/200505-162510_/__200505-162510-15.wav"
    "2020.05.24_M2_time_corrected/200505-211652_/__200505-211652-15.wav"
    "2020.05.24_M2_time_corrected/200506-135248_/__200506-135248-15.wav"
    "2020.05.24_M2_time_corrected/200507-043728_/__200507-043728-15.wav"
    "2020.05.24_M2_time_corrected/200507-065140_/__200507-065140-15.wav"
    "2020.05.24_M2_time_corrected/200507-075844_/__200507-075844-15.wav"
    "2020.05.24_M2_time_corrected/200508-042044_/__200508-042044-15.wav"
    "2020.05.24_M2_time_corrected/200508-065826_/__200508-065826-15.wav"
    "2020.05.24_M2_time_corrected/200508-122343_/__200508-122343-15.wav"
    "2020.05.24_M2_time_corrected/200508-172725_/__200508-172725-15.wav"
)

# Loop through the specific .wav files and convert them
for wav_file in "${wav_files[@]}"; do
    output_file="${output_dir}/$(basename "$wav_file" .wav)_converted.wav"

    # Resample to 8 kHz, and trim/pad to 8.2 seconds
    ffmpeg -i "$wav_file" -ar 8000 -af "apad=pad_dur=8.2" -t 8.2 "$output_file"
done

