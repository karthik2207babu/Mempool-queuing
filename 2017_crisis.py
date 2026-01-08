import heapq
import numpy as np
import matplotlib.pyplot as plt

print("\n--- Starting 2017 Crisis Simulation (ρ > 1) ---")

# -----------------------------
# 1. PARAMETERS (Crisis Mode)
# -----------------------------

# Real μ_tx = beta * batch_size = (1/600) * 3000 = 5 tx/sec
MU_TX = 5                        # Service capacity (tx/sec)
LAMBDA_RATE = 8                 # Crisis arrivals (tx/sec) → λ > μ_tx
BATCH_SIZE = 3000               # 3000 tx per block
SIMULATION_TIME = 86400         # 1 simulated day

# -----------------------------
# 2. Initialize System
# -----------------------------
mempool_priority_queue = []
log_queue_length = []
log_wait_times = []

time = 0.0
next_arrival_time = np.random.exponential(1.0 / LAMBDA_RATE)

# Block mining still exponential (M/M(k))
next_service_time = np.random.exponential(600)

print(f"λ = {LAMBDA_RATE}, μ_tx = {MU_TX}, ρ = {LAMBDA_RATE / MU_TX:.2f}")
print("ρ > 1 → UNSTABLE SYSTEM → Queue will explode.\n")
print("Running simulation...\n")

# -----------------------------
# 3. MAIN SIMULATION LOOP
# -----------------------------

while time < SIMULATION_TIME:

    if next_arrival_time < next_service_time:
        # --- ARRIVAL ---
        time = next_arrival_time

        fee = np.random.uniform(1, 100)
        heapq.heappush(mempool_priority_queue, (-fee, time))

        next_arrival_time = time + np.random.exponential(1.0 / LAMBDA_RATE)

        log_queue_length.append((time, len(mempool_priority_queue)))

    else:
        # --- SERVICE EVENT ---
        time = next_service_time

        for _ in range(BATCH_SIZE):
            if not mempool_priority_queue:
                break
            
            tx = heapq.heappop(mempool_priority_queue)
            fee_priority = -tx[0]
            arrival_time = tx[1]
            wait_time = time - arrival_time
            log_wait_times.append((fee_priority, wait_time))

        next_service_time = time + np.random.exponential(600)

print("--- Simulation Complete ---\n")
print(f"Total serviced transactions: {len(log_wait_times)}")
print(f"Final queue size: {len(mempool_priority_queue)} (should be huge)\n")

# -----------------------------
# 4. GRAPH: Queue Length (Crisis)
# -----------------------------

times = [t/3600 for (t, q) in log_queue_length]
queue_sizes = [q for (t, q) in log_queue_length]

plt.figure(figsize=(12, 7))
plt.plot(times, queue_sizes, color='black')
plt.title("Mempool Queue Explosion (2017 Crisis Simulation)\nλ > μ → Queue Diverges")
plt.xlabel("Time (Hours)")
plt.ylabel("Queue Length (Transactions)")
plt.grid(True)
plt.savefig("crisis_graph_queue_length.png")
print("Saved crisis_graph_queue_length.png")

# -----------------------------
# 5. GRAPH: Wait Time vs Fee
# -----------------------------

fees = [f for (f, w) in log_wait_times]
wait_times = [w/60 for (f, w) in log_wait_times]

plt.figure(figsize=(10, 6))
plt.scatter(fees, wait_times, s=5, alpha=0.3, color='black')
plt.title("Wait Time vs Fee During Crisis (2017 Simulation)")
plt.xlabel("Transaction Fee (sat/vB)")
plt.ylabel("Wait Time (Minutes)")
plt.grid(True)
plt.savefig("crisis_graph_wait_vs_fee.png")
print("Saved crisis_graph_wait_vs_fee.png")

print("\nCrisis simulation finished successfully.")
