#!/bin/bash

# Check if ffmpeg is installed
if ! command -v ffmpeg &> /dev/null; then
    echo "ffmpeg could not be found. Please install it first."
    exit 1
fi

# List of specific .pcm files to convert
pcm_files=(
    "2020.05.24_M2_time_corrected/200503-011509_/__200503-011509-15.pcm"
    "2020.05.24_M2_time_corrected/200503-131921_/__200503-131921-15.pcm"
    "2020.05.24_M2_time_corrected/200503-133031_/__200503-133031-15.pcm"
    "2020.05.24_M2_time_corrected/200503-153306_/__200503-153306-15.pcm"
    "2020.05.24_M2_time_corrected/200504-075300_/__200504-075300-15.pcm"
    "2020.05.24_M2_time_corrected/200504-155310_/__200504-155310-15.pcm"
    "2020.05.24_M2_time_corrected/200504-204419_/__200504-204419-15.pcm"
    "2020.05.24_M2_time_corrected/200504-221346_/__200504-221346-15.pcm"
    "2020.05.24_M2_time_corrected/200505-010117_/__200505-010117-15.pcm"
    "2020.05.24_M2_time_corrected/200505-015657_/__200505-015657-15.pcm"
    "2020.05.24_M2_time_corrected/200505-115847_/__200505-115847-15.pcm"
    "2020.05.24_M2_time_corrected/200505-143544_/__200505-143544-15.pcm"
    "2020.05.24_M2_time_corrected/200505-162510_/__200505-162510-15.pcm"
    "2020.05.24_M2_time_corrected/200505-211652_/__200505-211652-15.pcm"
    "2020.05.24_M2_time_corrected/200506-135248_/__200506-135248-15.pcm"
    "2020.05.24_M2_time_corrected/200507-043728_/__200507-043728-15.pcm"
    "2020.05.24_M2_time_corrected/200507-065140_/__200507-065140-15.pcm"
    "2020.05.24_M2_time_corrected/200507-075844_/__200507-075844-15.pcm"
    "2020.05.24_M2_time_corrected/200508-042044_/__200508-042044-15.pcm"
    "2020.05.24_M2_time_corrected/200508-065826_/__200508-065826-15.pcm"
    "2020.05.24_M2_time_corrected/200508-122343_/__200508-122343-15.pcm"
    "2020.05.24_M2_time_corrected/200508-172725_/__200508-172725-15.pcm"
)

# Loop through the specified .pcm files and convert them to .wav format
for pcm_file in "${pcm_files[@]}"; do
    if [[ -f "$pcm_file" ]]; then
        output_file="${pcm_file%.pcm}.wav"
        if ffmpeg -f s16le -ar 44100 -ac 2 -i "$pcm_file" "$output_file"; then
            echo "Converted: $pcm_file -> $output_file"
        else
            echo "Failed to convert: $pcm_file"
        fi
    else
        echo "File not found: $pcm_file"
    fi
done

