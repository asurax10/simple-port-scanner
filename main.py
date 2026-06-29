import socket
import threading
import time
from scanner.core import scan_range


target = input("Enter target (IP or domain): ")

start_time =  time.time()

print(f"\nScanning {target}...\n")

results = scan_range(target)


if results:

    print("Open ports found:\n")

    for item in results:

        print(f"Port {item['port']} OPEN")

        if item["banner"]:
            print(f"  Service: {item['banner'][:100]}")

else:
    print("No open ports found.")

end_time = time.time()

print(f"\nPorts scanned: 1024")
print(f"Time taken: {end_time - start_time:.2f} seconds")

print("\nScan complete.")
