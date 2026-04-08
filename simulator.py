import random
import os

# Create Output folder if not exists
os.makedirs("Output", exist_ok=True)

# Ask for user input
student_id = input("Enter your student ID: ")
algo = input("Scheduling algorithm – (1) FCFS (2) RR (3) SJF (4) Priority (5) All: ")
num_processes = int(input("No. of Processes in the system: "))

# Generate random process data
processes = []
for pid in range(1, num_processes + 1):
    arrival = random.randint(0, 10)
    burst = random.randint(1, 10)
    processes.append({"pid": pid, "arrival": arrival, "burst": burst})

# Prepare output filename
filename = f"Output/simulation_results_{student_id}.tex"

# Write to file
with open(filename, "w") as f:
    f.write("PID\tArrival\tBurst\n")
    for p in processes:
        line = f"{p['pid']}\t{p['arrival']}\t{p['burst']}\n"
        f.write(line)

print(f"Simulation done! Output saved to {filename}")
