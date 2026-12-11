### Dataset Preprocessor CLI
#### Video Demo:https://drive.google.com/file/d/1nUW78vSe-mb6fTQt4RXydno3b8xSOpon/view?usp=sharing
#### Description:

**Dataset Preprocessor CLI** is a command-line data cleaning and preprocessing utility built in Python for machine learning and data science workflows. Raw datasets exported from real-world sensors, forms, or logs frequently contain missing values, inconsistent scales across numerical features, and statistical outliers that degrade model training accuracy. This tool automates the essential preprocessing pipeline directly from the terminal without requiring heavy external dependencies.

When executed with an input CSV file path and an output CSV file path, the program reads tabular data, handles missing entries, detects statistical anomalies using Z-scores, normalizes numerical columns into a `[0, 1]` range using Min-Max scaling, and exports a clean, model-ready CSV file alongside a terminal summary report.

### Project Structure

- **`project.py`**: The core application containing the CLI entry point (`main`) and three standalone top-level data processing functions:
  1. `clean_missing_values(rows, strategy="mean")`: Scans tabular rows for missing value tokens (`""`, `"NA"`, `"N/A"`, `"NaN"`, `"null"`, `"None"`). Depending on the chosen strategy, it either drops incomplete records (`"drop"`) or imputes missing numerical fields using the column arithmetic mean (`"mean"`).
  2. `normalize_column(values)`: Applies Min-Max feature scaling to transform a list of floating-point numbers into the `[0.0, 1.0]` interval. It safely handles edge cases such as empty lists or constant-value columns where `max == min` to prevent zero-division errors.
  3. `detect_outliers(values, threshold=2.0)`: Computes the sample mean and sample standard deviation to identify values whose absolute Z-score exceeds the specified threshold.
- **`test_project.py`**: A comprehensive `pytest` test suite verifying normal behavior, edge cases (empty inputs, constant columns, missing tokens), and `ValueError` exception handling across all three processing functions.
- **`raw.csv`**: A sample dataset containing missing values and an extreme salary outlier used to demonstrate the preprocessing pipeline.

### Usage

Run the script from the terminal by passing the source CSV file and destination CSV file as command-line arguments:

```bash
python project.py raw.csv clean.csv
