import heapq
import numpy as np
import matplotlib.pyplot as plt
import csv

print("--- Starting Model B (M/G(k) - Renewal) Simulation ---")

MU_RATE = 1.0 / 600.0
BATCH_SIZE = 3000
SIMULATION_TIME = 86400 * 3
ARRIVAL_DATA_FILE = 'arrivals_data.csv'

print(f"Loading arrival data from {ARRIVAL_DATA_FILE}...")
inter_arrivals = []
try:
    with open(ARRIVAL_DATA_FILE, 'r') as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            inter_arrivals.append(float(row[0]))
except FileNotFoundError:
    print(f"ERROR: {ARRIVAL_DATA_FILE} not found.")
    exit()
print(f"Loaded {len(inter_arrivals)} arrival events.")

mempool_priority_queue = []
log_wait_times = []
log_queue_length = []

time = 0.0
arrival_index = 0

if not inter_arrivals:
    print("ERROR: No arrival data loaded.")
    exit()
next_arrival_time = inter_arrivals[arrival_index]
arrival_index += 1

mean_service_time = 1.0 / MU_RATE
k_shape = 10.0
theta_scale = mean_service_time / k_shape
next_service_time = np.random.gamma(k_shape, theta_scale)

print("MODEL B (M/G/k): Using Renewal (Gamma) service.")
print("Simulation is running...")

while time < SIMULATION_TIME:
    if next_arrival_time == float('inf') and not mempool_priority_queue:
        break

    if next_arrival_time < next_service_time:
        time = next_arrival_time
        fee = np.random.uniform(1.0, 100.0)
        heapq.heappush(mempool_priority_queue, (-fee, time))

        if arrival_index < len(inter_arrivals):
            next_arrival_time = time + inter_arrivals[arrival_index]
            arrival_index += 1
        else:
            next_arrival_time = float('inf')

        log_queue_length.append((time, len(mempool_priority_queue)))
    else:
        time = next_service_time
        for _ in range(BATCH_SIZE):
            if not mempool_priority_queue:
                break
            tx = heapq.heappop(mempool_priority_queue)
            fee_priority = -tx[0]
            arrival_time = tx[1]
            wait_time = time - arrival_time
            log_wait_times.append((fee_priority, wait_time))

        next_service_time = time + np.random.gamma(k_shape, theta_scale)

print("--- Simulation Complete ---")

with open('log_wait_times_mgk.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['fee', 'wait_time_seconds'])
    writer.writerows(log_wait_times)
print(f"Saved {len(log_wait_times)} wait time data points to log_wait_times_mgk.csv")

with open('log_queue_length_mgk.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['time_seconds', 'queue_length'])
    writer.writerows(log_queue_length)
print(f"Saved {len(log_queue_length)} queue length data points to log_queue_length_mgk.csv")

print("\n--- Generating Graphs for Model B ---")

fees = [item[0] for item in log_wait_times]
wait_times_seconds = [item[1] for item in log_wait_times]
wait_times_minutes = [t / 60.0 for t in wait_times_seconds]

plt.figure(figsize=(10, 6))
plt.scatter(fees, wait_times_minutes, alpha=0.3, s=5, color='blue')
plt.title('Graph 2A: Wait Time vs. Transaction Fee (M/G(k) Model)')
plt.xlabel('Fee Paid (Simulated sat/vB)')
plt.ylabel('Wait Time (Minutes)')
plt.grid(True)
plt.savefig('graph_wait_vs_fee_mgk.png')
print("Saved graph_wait_vs_fee_mgk.png")

times_hours = [item[0] / 3600.0 for item in log_queue_length]
queue_lengths = [item[1] for item in log_queue_length]

plt.figure(figsize=(12, 7))
plot_stride = 500
plt.plot(times_hours[::plot_stride], queue_lengths[::plot_stride], label='Model B: M/G(k)', color='blue', alpha=0.7)
plt.title('Graph 2B: Queue Length vs. Time (M/G(k) Model)')
plt.xlabel('Time (Simulated Hours)')
plt.ylabel('Queue Length')
plt.legend()
plt.grid(True)
plt.savefig('graph_queue_vs_time_mgk.png')
print("Saved graph_queue_vs_time_mgk.png")

print("\nModel B script finished.")
