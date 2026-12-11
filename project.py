import csv
import math
import statistics
import sys


def main():
    if len(sys.argv) != 3:
        sys.exit("Usage: python project.py input.csv output.csv")

    input_file = sys.argv[1]
    output_file = sys.argv[2]

    try:
        with open(input_file, mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            fieldnames = reader.fieldnames
            if not fieldnames:
                sys.exit("Error: CSV file is empty or missing headers.")
            rows = list(reader)
    except FileNotFoundError:
        sys.exit(f"Error: File '{input_file}' not found.")

    cleaned_rows = clean_missing_values(rows, strategy="mean")
    if not cleaned_rows:
        sys.exit("Error: No valid rows remaining after cleaning.")

    for col in fieldnames:
        try:
            col_values = [float(row[col]) for row in cleaned_rows]
        except ValueError:
            continue

        outliers = detect_outliers(col_values, threshold=2.0)
        normalized = normalize_column(col_values)

        for i, row in enumerate(cleaned_rows):
            row[col] = f"{normalized[i]:.4f}"

        print(f"Column '{col}': normalized {len(col_values)} values, detected {len(outliers)} outlier(s).")

    with open(output_file, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(cleaned_rows)

    print(f"Saved cleaned dataset to '{output_file}'.")


def clean_missing_values(rows, strategy="mean"):
    if not rows:
        return []
    if strategy not in ("mean", "drop"):
        raise ValueError("Strategy must be 'mean' or 'drop'")

    missing_tokens = {"", "na", "n/a", "nan", "null", "none"}
    headers = list(rows[0].keys())

    if strategy == "drop":
        cleaned = []
        for row in rows:
            if all(str(row.get(h, "")).strip().lower() not in missing_tokens for h in headers):
                cleaned.append(dict(row))
        return cleaned

    col_means = {}
    for h in headers:
        valid_nums = []
        for row in rows:
            val = str(row.get(h, "")).strip()
            if val.lower() not in missing_tokens:
                try:
                    valid_nums.append(float(val))
                except ValueError:
                    pass
        if valid_nums:
            col_means[h] = statistics.mean(valid_nums)

    cleaned = []
    for row in rows:
        new_row = dict(row)
        for h in headers:
            val = str(new_row.get(h, "")).strip()
            if val.lower() in missing_tokens and h in col_means:
                new_row[h] = f"{col_means[h]:.4f}"
        cleaned.append(new_row)

    return cleaned


def normalize_column(values):
    if not values:
        return []
    min_val = min(values)
    max_val = max(values)
    if math.isclose(max_val, min_val):
        return [0.0 for _ in values]
    return [(x - min_val) / (max_val - min_val) for x in values]


def detect_outliers(values, threshold=2.0):
    if threshold <= 0:
        raise ValueError("Threshold must be positive")
    if len(values) < 2:
        return []
    mean_val = statistics.mean(values)
    stdev_val = statistics.stdev(values)
    if math.isclose(stdev_val, 0.0):
        return []
    return [x for x in values if abs((x - mean_val) / stdev_val) > threshold]


if __name__ == "__main__":
    main()
