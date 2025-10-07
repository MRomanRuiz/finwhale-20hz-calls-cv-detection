# finwhale-20hz-calls-cv-detection
MATLAB code and example data for automatic detection of fin whale 20 Hz calls using signal processing and computer vision techniques. Includes reproducible scripts, and documentation to facilitate analysis and replication of the study’s results.

## Table of Contents
1. [Requirements](#requirements)
2. [Structure](#structure)
    - [Main files](#main-files)
    - [AADC dataset scripts](#aadc-dataset-scripts)
3. [Usage](#usage)
4. [Reference](#reference)

## Requirements

- MATLAB R2024a or newer
  - Required Toolboxes: Signal Processing, Image Processing
- R 4.0.x or newer
  - Required libraries: stringr, suncalc, lubridate
- Python 3.6 or newer
  - Required libraries: pandas, numpy, datetime

## Structure
### Main files
**Function `circleCalculation`**
This MATLAB function processes spectrogram images to detect circular dark regions associated with fin whale call signals. The method applies morphological erosion with a circular structuring element, followed by circle detection using `imfindcircles`. Detections are filtered by position and size.

- **Input parameters**:
  - `dir`: Image directory  
  - `type`: Recording type (`"OR"` or `"AADC"`)  
  - `rep`: Visualisation flag  
  - `sensitivity`: Detection sensitivity  

- **Output parameters**:
  - `detections`: Number of detections per image  
  - `centers`: Circle coordinates  
  - `radii`: Radii of detected circles  

**Function `filterImage`**
This MATLAB function computes the filtered version of a given image by performing a pixel-wise intensity transformation. This sequence enhances features for subsequent processing steps.
The process involves:
- Inverting the image  
- Subtracting the original image  
- Inverting the result  


### AADC dataset scripts
This folder contains scripts for preprocessing data, calculating auxiliary information, and analyzing automatic detection results of fin whale calls across different campaigns and locations.

**Script `SunlightTimesCalculation`**  
This R script processes a list of image filenames to extract dates, compute sunrise and sunset times, and adjust them to the local time zone.

- **Input parameters**:
  - CSV file with image names (e.g., `Casey2017.csv`)
  - Geographical coordinates (`lat`, `lon`)
  - Time zone adjustment (e.g., UTC+1)

- **Output parameters**:
  - `info`: Data frame containing dawn, sunrise, sunset, and dusk times for each date. (e.g., `infoC14.csv`)

The method parses dates from the filenames, computes solar times using `getSunlightTimes`, adjusts them by the specified time offset, and stores the results in a single data frame for further analysis or export.

**Script `resultAnalysis`**  
This MATLAB function analyzes detection results, computes metrics, and generates plots.

- **Input parameters**:
  - `.mat` files with detection results (e.g. (`Casey2014.mat`)

- **Output parameters**:
  - Performance metrics
  - Visualizations and plots

The function loads detection results, calculates relevant statistics, and produces graphical summaries for evaluation.

**Function `C14.py`, `C17.py`, `K14.py`, `K15.py`**  
These Python scripts process campaign-specific data, extracting and enriching metadata from CSV files.

- **Input parameters**:
  - CSV files with recording metadata (e.g. `infoC14.csv` and `Casey2014.csv`)

- **Output parameters**:
  - Table with each recording and the period of the day it belongs to. This information is kept in `Data_AADC.mat`.

The scripts read metadata, perform necessary transformations, and output enriched datasets for further analysis.

## Usage
1. **Detect fin whale calls:**  
Run the MATLAB function `circleCalculation` to identify circular regions in spectrograms corresponding to fin whale calls. Includes use of `filterImage` function.

2. **Analyze detection results:**  
Use the MATLAB script `resultAnalysis.m` to compute performance metrics and generate visualizations from the `.mat` results files.

Files for preprocessing are compatible with new detections and can be reused for future analyses, but existing information is provided for reference.

## Reference

This code accompanies the study **Automated detection of 20 Hz fin whale calls using computer vision techniques**.  
The AADC audio recordings used in this project are available at:  
[https://data.aad.gov.au/metadata/records/AAS_4102_longTermAcousticRecordings](https://data.aad.gov.au/metadata/records/AAS_4102_longTermAcousticRecordings)
