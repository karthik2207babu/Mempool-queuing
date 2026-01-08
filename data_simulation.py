import numpy as np
import csv

print("--- Starting 0: Data Generation ---")

# --- Parameters ---
LAMBDA_RATE = 4.07      # 4.07 arrivals/sec
SIMULATION_TIME = 86400 * 3 # 3 days
OUTPUT_FILE = 'arrivals_data.csv'


avg_arrivals = SIMULATION_TIME * LAMBDA_RATE
num_to_generate = int(avg_arrivals * 1.10) 

print(f"Generating {num_to_generate} inter-arrival times...")


inter_arrival_times = np.random.exponential(1.0 / LAMBDA_RATE, num_to_generate)

# --- Save to File ---
with open(OUTPUT_FILE, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['inter_arrival_time'])
    for t in inter_arrival_times:
        writer.writerow([t])

print(f"--- Saved arrival data to {OUTPUT_FILE} ---")