import csv
import random

rows = []

# Fuel Waster (label = 0)
for _ in range(400):
    rows.append([
        random.uniform(20, 35),      # avg_speed
        random.uniform(3800, 5000),  # avg_rpm
        random.randint(5, 8),        # gear_changes
        random.randint(8, 15),       # sudden_brakes
        random.uniform(15, 30),      # idle_time
        random.uniform(0.6, 0.9),    # throttle_variance
        random.uniform(5, 15),       # distance
        random.uniform(15, 30),      # ride_time
        0
    ])

# Average Rider (label = 1)
for _ in range(400):
    rows.append([
        random.uniform(35, 50),
        random.uniform(3000, 3800),
        random.randint(3, 5),
        random.randint(4, 8),
        random.uniform(8, 15),
        random.uniform(0.3, 0.6),
        random.uniform(10, 20),
        random.uniform(20, 35),
        1
    ])

# Fuel Efficient (label = 2)
for _ in range(400):
    rows.append([
        random.uniform(45, 60),
        random.uniform(2200, 2800),
        random.randint(1, 2),
        random.randint(0, 2),
        random.uniform(1, 5),
        random.uniform(0.1, 0.25),
        random.uniform(15, 30),
        random.uniform(25, 45),
        2
    ])

with open("dataset/riding_data.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow([
        "avg_speed", "avg_rpm", "gear_changes", "sudden_brakes",
        "idle_time", "throttle_variance", "distance", "ride_time", "label"
    ])
    writer.writerows(rows)

print("Dataset generated successfully")
