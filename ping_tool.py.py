import os
import platform
import time
import socket
import matplotlib.pyplot as plt

def ping_host(host, count):
    param = "-n" if platform.system().lower() == "windows" else "-c"
    command = f"ping {param} {count} {host}"

    print(f"\nPinging {host} {count} times...\n")
    start_time = time.time()
    output = os.popen(command).read()
    end_time = time.time()

    # Save output to .txt
    with open("ping_results.txt", "w") as f:
        f.write(output)

    # Resolved Hostname
    try:
        resolved = socket.gethostbyaddr(socket.gethostbyname(host))[0]
        print(f"Resolved Hostname: {resolved}")
    except:
        print("Could not resolve hostname.")

    # Packet Loss
    loss_line = [line for line in output.splitlines() if "Lost = " in line or "loss" in line]
    if loss_line:
        print("Packet Loss Info:", loss_line[0])

    # Success or fail
    if "Received = 0" in output or "0 received" in output:
        print(f"\nPing to {host} failed ❌")
    else:
        print(f"\nPing to {host} successful ✅")

    # Total time
    print(f"Total Time Taken: {round(end_time - start_time, 2)} seconds")

    # Extract ping times
    ping_times = []
    for line in output.splitlines():
        if "time=" in line:
            try:
                time_part = line.split("time=")[1].split()[0].replace("ms", "")
                ping_times.append(float(time_part))
            except:
                pass

    if ping_times:
        # Save to CSV
        with open("ping_data.csv", "w") as f:
            f.write("Ping #,Time (ms)\n")
            for i, t in enumerate(ping_times, start=1):
                f.write(f"{i},{t}\n")

        # Plot graph
        plt.plot(ping_times, marker='o', linestyle='--', color='blue')
        plt.title(f"Ping Times to {host}")
        plt.xlabel("Ping #")
        plt.ylabel("Time (ms)")
        plt.grid(True)
        plt.show()
    else:
        print("⚠️ No ping times recorded, graph skipped.")

# Main
if __name__ == "__main__":
    host = input("Enter host (e.g. google.com or 8.8.8.8): ")
    count = input("How many pings?: ")
    if not count.isdigit():
        print("Invalid count input.")
    else:
        ping_host(host, count)
