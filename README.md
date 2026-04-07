# Beehive Swarming Prediction from Audio Signals

A research-oriented machine learning project focused on **predicting beehive swarming events from acoustic recordings**. This work combines **audio signal processing**, **feature engineering**, **feature selection**, and **regression modeling** to identify key audio indicators of swarming and support early warning for beekeepers.

The project was developed as part of a semester-long **audio-based ML assignment**, with an emphasis on reproducibility, interpretability, and real-world practical relevance.

---

## Overview

Swarming is a natural event in which a bee colony splits and part of the colony leaves the hive to establish a new one. Although biologically normal, swarming can reduce hive productivity and may lead to management challenges for beekeepers if not detected in advance.

Traditional hive monitoring relies on periodic physical inspection, which is time-consuming, labor-intensive, and often impractical when the apiary is located far from the beekeeper’s home. Acoustic monitoring provides a non-invasive alternative: microphones can continuously capture hive sounds, and machine learning can be used to detect patterns associated with imminent swarming.

This project investigates whether **audio-derived features** can be used to estimate the **number of days remaining until a swarming event**.

---

## Project Goals

The main goals of this project are:

- identify audio features associated with pre-swarming behavior,
- build a reproducible audio-processing and machine learning pipeline,
- predict **days till swarming** from hive sound recordings,
- evaluate the usefulness of feature selection for model simplification,
- provide interpretable results that could support remote alert systems for beekeepers.

---

## Academic Context

- **Project Type:** Semester project
- **Domain:** Audio Processing / Machine Learning / Applied Data Science
- **Topic:** Swarming detection using beehive acoustic recordings
- **Author:** Jafar Hasanli
- **Institution:** Eötvös Loránd University
- **Student ID:** V1J91S

---

## Problem Statement

The central problem addressed in this project is:

> Can we use beehive audio recordings to predict how close a hive is to a swarming event?

This was treated as a **regression task**, where the target variable is:

- **days_till_swarming** = number of days between the recording date and the known swarming event date.

The long-term motivation is to support a **remote alert system** that helps beekeepers visit the apiary only when intervention is likely needed.

---

## Dataset Description

The dataset consists of **microphone recordings from beehives**, originally stored in **PCM (Pulse Code Modulation)** format.

### File naming convention
Example:

```
200520-022602-33.pcm
```

Meaning:

* **200520** → recording date: 2020-05-20
* **022602** → recording time: 02:26:02
* **33** → hive identifier
* **.pcm** → raw Pulse Code Modulation audio

### Labels

The project also uses a label file:

```
labels.xlsx
```

which contains annotated events. For this project, the selected event type is:

* **Swarming**

Known swarming dates were used as ground truth to compute the regression target.

---

## Chosen Focus

This project focuses on:

## **Swarming detection**

instead of foulbrood detection.

### Why swarming?

* Swarming has more directly interpretable acoustic changes.
* The dataset contains hives with known swarming events.
* The assignment explicitly allowed choosing one event type for the semester.
* Swarming has immediate practical relevance for proactive hive management.

---

## Research Questions

This project investigates the following questions:

* What acoustic features are most informative before a swarming event?
* Can machine learning predict the number of days until swarming with useful accuracy?
* Does feature selection improve interpretability without reducing performance?
* Which extracted audio features behave like potential **key audio components** of swarming?

---

## Workflow Summary

The project follows a full ML pipeline:

1. **Convert raw PCM audio to WAV**
2. **Parse recording timestamps from filenames**
3. **Assign labels based on known swarming dates**
4. **Filter recordings to the 4 weeks before swarming**
5. **Extract audio features**
6. **Train a machine learning model**
7. **Select the most important features**
8. **Retrain the model on reduced features**
9. **Generate predictions and visualizations**
10. **Interpret the most informative audio components**

---

## Methodology

### 1. Audio Conversion

The original recordings were stored as raw PCM files. To enable convenient processing with Python audio libraries, they were converted to **WAV** format.

#### Conversion details

* Sample rate: **8000 Hz**
* Channels: **1 (mono)**
* Bit depth: **16-bit**
* Tool used: **FFmpeg**

### 2. Label Construction

To formulate the problem as supervised learning, each recording was assigned a target:

```
days_till_swarming = swarming_date - recording_date
```

#### Labeling procedure

* extract the date from the filename,
* convert the date to a Python datetime object,
* match the hive ID with the known swarming date,
* compute the difference in days,
* keep only recordings from the **28 days before swarming**.

This created a labeled dataset for regression.

### 3. Temporal Filtering

Only recordings from the **4 weeks before each swarming event** were retained.

#### Why 4 weeks?

This period was chosen because:

* it is close enough to the event to capture relevant acoustic changes,
* it reduces noise from unrelated earlier hive behavior,
* it keeps the dataset focused on predictive signals.

### 4. Feature Extraction

A set of spectral, temporal, and cepstral features was extracted from each audio file.

#### Extracted feature groups

##### Spectral features

* Spectral Centroid
* Spectral Bandwidth
* Spectral Rolloff

##### Temporal features

* Root Mean Square (RMS)
* Zero-Crossing Rate (ZCR)

##### Cepstral features

* MFCC 1 to MFCC 13

These features were summarized and stored in tabular form for model training.

### 5. Feature Selection

A Random Forest regressor was first trained on all extracted features. Its feature importance scores were then used to identify the most predictive subset.

Selected top features included:

* `mfcc_5_mean`
* `mfcc_8_mean`
* `spectral_bandwidth_mean`
* `rms_mean`
* `mfcc_6_mean`
* `mfcc_3_mean`

### 6. Model Training

The main model used in this project was:

* **Random Forest Regressor**

Two versions were trained:

* **Model 1:** trained on all features
* **Model 2:** retrained on selected top features

### 7. Evaluation

The models were evaluated using:

* **Mean Absolute Error (MAE)**
* **Mean Squared Error (MSE)**
* **R² Score**

---

## Extracted Audio Features

The following feature families were used in the project:

### Spectral Features

These describe how energy is distributed across frequencies.

* **Spectral Centroid**
  Represents the “center of mass” of the spectrum.

* **Spectral Bandwidth**
  Measures how spread out the spectrum is.

* **Spectral Rolloff**
  Frequency below which most of the spectral energy is contained.

### Temporal Features

These describe time-domain signal behavior.

* **RMS**
  Represents signal energy or loudness.

* **Zero-Crossing Rate**
  Measures how often the waveform crosses zero, often linked to noisiness or signal complexity.

### MFCC Features

Mel-Frequency Cepstral Coefficients are compact descriptors of the spectral envelope and are widely used in speech and audio analysis.

In this project, MFCCs helped capture subtle tonal differences in hive sounds that may indicate pre-swarming behavior.

---

## Why These Features?

These features were selected because together they provide a broad representation of hive acoustics:

* **Spectral features** capture overall frequency structure,
* **Temporal features** capture energy and dynamic variation,
* **MFCCs** capture tonal and perceptual characteristics.

This combination offers a balanced way to represent audio patterns that may change before swarming.

---

## Main Results

### Model 1 — Random Forest using all features

* **MAE:** 1.39 days
* **MSE:** 6.08
* **R²:** 0.86

### Model 2 — Random Forest using selected features

* **MAE:** 1.37 days
* **MSE:** 6.09
* **R²:** 0.86

### Interpretation

The reduced-feature model performed approximately as well as the full-feature model, while being:

* simpler,
* easier to interpret,
* potentially more efficient for real-time deployment.

This suggests that a smaller number of carefully selected audio features may already capture most of the predictive information.

---

## Feature Importance

The first Random Forest model identified several particularly important features, including:

* `mfcc_5_mean`
* `mfcc_8_mean`
* `spectral_bandwidth_mean`
* `rms_mean`

These features can be interpreted as candidate **key audio components** for swarming prediction.

---

## Repository Structure

```
├───beehive-swarming-prediction
│   │   .gitignore
│   │   README.md
│   │   requirements.txt
│   │   Swarming_Detection_Presentation.ipynb
│   │   swarming_Report.pdf
│   │
│   ├───data
│   │       hive_features_with_audio_features.csv
│   │       hive_features_with_labels.csv
│   │       labels.xlsx
│   │       new_features.csv
│   │       predictions.csv
│   │
│   ├───models
│   │       random_forest_regressor.joblib
│   │       retrained_random_forest_regressor.joblib
│   │       retrained_scaler.joblib
│   │       scaler.joblib
│   │
│   ├───plots
│   │       feature_importance.png
│   │       hive_15_predictions.png
│   │       hive_24_predictions.png
│   │       hive_33_predictions.png
│   │
│   ├───results
│   │       15_Days_till_swarming.png
│   │       24_Days_till_swarming.png
│   │       33_Days_till_swarming.png
│   │       Feature_importance.png
│   │       hive_features_with_audio_features.png
│   │       hive_features_with_audio_features2.png
│   │       hive_features_with_labels.png
│   │       new_features.png
│   │       pipeline_diagram.png
│   │       predictions.png
│   │       swarming_Jafar_hasanli_pisolan.pdf
│   │       swarming_Jafar_hasanli_v1j91s.pdf
│   │
│   └───scripts
│           anca2cover.sh
│           ancaqconvert.sh
│           covert2.sh
│           create_newfeatures.py
│           Cross-Validation.py
│           Evaluate_Model_Performance.py
│           Feature_extraction.py
│           Genetic_Algorithm.py
│           Predict.py
│           Retrain_model.py
│           Train_model.py
│           Update_csv.py
│           Visualize_predictions.py
```

---

## Main Scripts

### `feature_extraction.py`

Extracts spectral, temporal, and MFCC-based audio features from hive recordings.

### `update_csv.py`

Builds or updates structured CSV datasets with labels and extracted features.

### `train_model.py`

Trains the first Random Forest regressor using all extracted features.

### `retrain_model.py`

Retrains the model using only the selected top features.

### `evaluate_model_performance.py`

Computes performance metrics such as MAE, MSE, and R².

### `cross_validation.py`

Performs model validation across folds to assess stability.

### `genetic_algorithm.py`

Contains feature selection or optimization-related experimentation.

### `create_new_features.py`

Builds a reduced feature dataset based on selected important features.

### `predict.py`

Uses the trained model to predict days till swarming for unseen samples.

### `visualize_predictions.py`

Creates plots showing predicted swarming trends for each hive.

### Shell scripts

The shell scripts are used for batch conversion of raw audio files into WAV format for downstream processing.

---

## Installation

Clone the repository:

```
git clone https://github.com/jafarhasanli/beehive-swarming-prediction.git
cd beehive-swarming-prediction
```

Install dependencies:

```
pip install -r requirements.txt
```

---

## Suggested Dependencies

Typical libraries used in this project include:

* pandas
* numpy
* matplotlib
* scikit-learn
* librosa
* scipy
* joblib
* openpyxl
* jupyter

Additional tools:

* FFmpeg

---

## How to Run

### 1. Convert raw PCM files to WAV

```
bash scripts/convert_pcm_to_wav.sh
```

or batch conversion:

```
bash scripts/batch_convert_pcm.sh
```

### 2. Build labeled dataset

```
python scripts/update_csv.py
```

### 3. Extract audio features

```
python scripts/feature_extraction.py
```

### 4. Train baseline model

```
python scripts/train_model.py
```

### 5. Evaluate baseline model

```
python scripts/evaluate_model_performance.py
```

### 6. Select top features and retrain

```
python scripts/create_new_features.py
python scripts/retrain_model.py
```

### 7. Generate predictions

```
python scripts/predict.py
```

### 8. Visualize results

```
python scripts/visualize_predictions.py
```

---

## Outputs

The project produces the following outputs:

* labeled hive recordings dataset,
* audio feature matrix,
* reduced feature dataset,
* trained Random Forest models,
* saved scalers,
* predictions for unseen recordings,
* feature importance plots,
* per-hive swarming prediction plots,
* final report in PDF format.

---

## Practical Relevance

This project is directly relevant to **smart beekeeping** and **remote agricultural monitoring**.

A reliable swarming prediction system could help beekeepers:

* reduce unnecessary yard visits,
* respond earlier to emerging swarming behavior,
* improve hive management efficiency,
* support future IoT-based monitoring systems.

---

## Limitations

This repository has several important limitations:

* The dataset is relatively small and focused on a limited number of hives.
* The target event dates are based on observed swarming records and may not capture all biological variability.
* Hyperparameter optimization was limited.
* The project focused only on **swarming**, not foulbrood detection.
* Generalization to new apiaries or hardware setups would require additional validation.

---

## Future Work

Possible future improvements include:

* more extensive hyperparameter tuning,
* stronger feature selection methods such as full genetic optimization,
* comparison with other regressors such as XGBoost, SVR, or neural models,
* incorporation of environmental sensor data,
* real-time inference pipeline for deployment,
* testing on more hives and larger datasets,
* reducing prediction error below 1 day.

---

## Why This Project Matters for My Portfolio

This project demonstrates practical experience in:

* audio signal processing,
* feature engineering,
* supervised machine learning,
* regression modeling,
* model interpretability,
* feature importance analysis,
* applied ML for real-world decision support.

It reflects my interest in building machine learning systems that are both **technically sound** and **practically useful**.

---

## Author

**Jafar Hasanli**
Computer Science Student
Eötvös Loránd University
Budapest, Hungary

---

## Report

The full academic report is included in:

```
results/reports/swarming_jafar_hasanli_v1j91s.pdf
```

---

## References

1. Semester project brief provided by the course instructor.
2. Related paper on audio feature extraction and processing flow suggested in the assignment.
3. Additional literature on IoT in beekeeping, swarming prediction, and acoustic hive monitoring referenced in the report.

---

## License

This repository is shared for academic, educational, and portfolio purposes.

If you reuse or extend this work, please provide proper attribution and clearly indicate any modifications.