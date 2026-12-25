
import hashlib
import os
import json

FOLDER = "monitored_files"
DATABASE = "hashes.json"


# Calculate SHA-256 hash
def calculate_hash(filepath):
    sha = hashlib.sha256()

    with open(filepath, "rb") as file:
        sha.update(file.read())

    return sha.hexdigest()


# Scan all files
def scan_files():
    hashes = {}

    for filename in os.listdir(FOLDER):
        path = os.path.join(FOLDER, filename)

        if os.path.isfile(path):
            hashes[filename] = calculate_hash(path)

    return hashes


# Create original baseline
def create_baseline():
    hashes = scan_files()

    with open(DATABASE, "w") as file:
        json.dump(hashes, file, indent=4)

    print("\nBaseline created successfully!")


# Check file integrity
def check_integrity():
    if not os.path.exists(DATABASE):
        print("\nPlease create a baseline first!")
        return

    with open(DATABASE, "r") as file:
        old_hashes = json.load(file)

    new_hashes = scan_files()

    print("\n--- INTEGRITY SCAN RESULTS ---")

    for filename in old_hashes:
        if filename not in new_hashes:
            print("DELETED:", filename)

        elif old_hashes[filename] != new_hashes[filename]:
            print("MODIFIED:", filename)

        else:
            print("UNCHANGED:", filename)

    for filename in new_hashes:
        if filename not in old_hashes:
            print("NEW FILE:", filename)

    print("\nScan completed!")


# Main menu
print("\nFILE INTEGRITY MONITOR")
print("1. Create Baseline")
print("2. Check File Integrity")

choice = input("\nEnter your choice: ")

if choice == "1":
    create_baseline()

elif choice == "2":
    check_integrity()

else:
    print("Invalid choice!")
