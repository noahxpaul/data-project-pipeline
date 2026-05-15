# Employee Survey Data Pipeline

This project builds a complete data processing pipeline in Python to clean, analyze, and visualize employee survey data from a fictional company. The source dataset contains intentionally messy survey records collected from multiple office locations and entered manually, creating inconsistencies in formatting, missing values, and duplicate entries.

## Project Overview

The pipeline processes raw employee survey data by:

- Cleaning and standardizing the dataset
- Performing exploratory analysis
- Generating visual reports
- Exporting cleaned results

The project is structured around an object-oriented `DataPipeline` class that automates the full workflow.

---

## Features

### Data Cleaning

The pipeline handles the following cleaning tasks:

- Removes duplicate employees using `employee_id`
- Standardizes text formatting
- Normalizes department names
- Normalizes office locations
- Converts salary strings to numeric values
- Converts survey dates to datetime format
- Handles missing values
- Fixes invalid values:
  - Negative salaries
  - Unrealistic years of experience
  - Invalid satisfaction scores

A cleaning summary is printed to the terminal showing:

- Duplicate rows removed
- Missing values fixed
- Invalid values corrected

---

## Analysis Performed

The pipeline calculates:

- Average salary by department
- Average satisfaction score by department
- Headcount by office location
- Correlation between years of experience and salary
- Additional insight:
  - Average hours worked by office location

---

## Visualizations

The program generates charts automatically:

### Included Charts

- Bar chart of average salary by department
- Histogram of salary distribution

Saved as:

```bash
output/charts.png
```

---

## Project Structure

```bash
data-project-pipeline/
│
├── main.py
├── messy_employee_survey.csv
├── README.md
└── output/
    ├── clean_data.csv
    └── charts.png
```

---

## Requirements

Install dependencies:

```bash
pip install pandas matplotlib
```

---

## How to Run

Run the pipeline:

```bash
python main.py
```

---

## Output Files

After execution, the following files are created:

### Cleaned Dataset

```bash
output/clean_data.csv
```

Contains the cleaned and standardized survey data.

### Charts

```bash
output/charts.png
```

Contains generated visualizations.

---

## Technologies Used

- Python 3
- Pandas
- Matplotlib
- Object-Oriented Programming

---

## Class Design

The project uses a `DataPipeline` class with the following methods:

### `__init__(self, filepath)`

Loads the raw CSV file.

### `clean(self)`

Cleans and standardizes the data.

### `analyze(self)`

Performs summary analysis.

### `visualize(self, output_path="output/charts.png")`

Generates charts.

### `export(self, output_path="output/clean_data.csv")`

Exports cleaned dataset.

### `run(self)`

Runs the full pipeline in sequence.

---

## Learning Objectives

This project demonstrates practical experience with:

- Data cleaning
- Data validation
- Exploratory data analysis
- Visualization
- Python class design
- File handling
- Real-world dataset processing

