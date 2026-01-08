import matplotlib.pyplot as plt
import csv

mmk = []
mgk = []

# Load M/M(k)
with open("log_queue_length_mmk.csv") as f:
    r = csv.reader(f)
    next(r)
    for row in r:
        mmk.append((float(row[0]) / 3600, int(row[1])))

# Load M/G(k)
with open("log_queue_length_mgk.csv") as f:
    r = csv.reader(f)
    next(r)
    for row in r:
        mgk.append((float(row[0]) / 3600, int(row[1])))

plt.figure(figsize=(12, 7))
plt.plot([x[0] for x in mmk][::500], [x[1] for x in mmk][::500], label="M/M(k)", alpha=0.7)
plt.plot([x[0] for x in mgk][::500], [x[1] for x in mgk][::500], label="M/G(k)", alpha=0.7)
plt.legend()
plt.xlabel("Hours")
plt.ylabel("Queue Length")
plt.grid(True)
plt.title("M/M(k) vs M/G(k) Queue Comparison")
print("j")
plt.savefig("comparison_graph.png")
