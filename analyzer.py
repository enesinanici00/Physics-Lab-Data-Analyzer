# This tool analyzes measurement data from laboratory experiments.
# It calculates the mean, variance, and standard deviation.

import math

def calculate_mean(data):
    """Calculates the mean of the dataset."""
    return sum(data) / len(data)

def calculate_variance(data, mean):
    """Calculates the variance."""
    return sum((x - mean) ** 2 for x in data) / len(data)

def analyze_experiment(experiment_name, measurements):
    print(f"--- {experiment_name} ANALYSIS ---")
    
    n = len(measurements)
    mean = calculate_mean(measurements)
    variance = calculate_variance(measurements, mean)
    std_dev = math.sqrt(variance)
    standard_error = std_dev / math.sqrt(n)

    print(f"Measurement Count (N): {n}")
    print(f"Mean: {mean:.4f}")
    print(f"Standard Deviation: {std_dev:.4f}")
    print(f"Standard Error: {standard_error:.4f}")
    print("-" * 30)

# --- TEST DATA ---
# Sample force measurements from Physics lab (Newtons)
force_measurements = [9.8, 9.9, 10.1, 9.7, 10.0, 9.85, 9.95]

# Start experiment analysis
if __name__ == "__main__":
    analyze_experiment("Gravity Acceleration Experiment", force_measurements)
