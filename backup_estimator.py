def positive_input(message, data_type):
    while True:
        try:
            value = data_type(input(message))
            if value > 0:
                return value
            print("Error: Enter a positive value.")
        except ValueError:
            print("Error: Enter a valid number.")


print("=== Campus Lab Backup Estimator ===")

num_files = positive_input("Number of files: ", int)
total_mb = 0

for i in range(num_files):
    size = positive_input(f"Size of file {i + 1} (MB): ", float)
    total_mb += size

storage_gb = positive_input("Available storage (GB): ", float)
speed = positive_input("Transfer speed (Mbps): ", float)

storage_mb = storage_gb * 1024
time_seconds = (total_mb * 8) / speed

print("\n=== Backup Summary ===")
print(f"Total size: {total_mb:.2f} MB")
print(f"Estimated time: {time_seconds:.2f} seconds")

if total_mb <= storage_mb:
    print("Backup fits in available storage.")

    remaining_mb = storage_mb - total_mb
    remaining_percent = (remaining_mb / storage_mb) * 100

    print(f"Remaining storage: {remaining_mb:.2f} MB")

    if remaining_percent < 10:
        print("Warning: Less than 10% storage remaining.")
else:
    print("Insufficient storage.")