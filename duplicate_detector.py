
import hashlib
def format_size(size):
    if size < 1024:
        return f"{size} bytes"
    elif size < 1024 * 1024:
        return f"{size / 1024:.2f} KB"
    else:
        return f"{size / (1024 * 1024):.2f} MB"
from pathlib import Path

folder_path = input("Enter folder path: ")

folder = Path(folder_path)

if not folder.exists() or not folder.is_dir():
    print("Invalid folder path!")
    exit()

duplicates = {}

for file in folder.rglob("*"):
    if file.is_file():
        with open(file, "rb") as f:
            content = f.read()

        file_hash = hashlib.md5(content).hexdigest()

        if file_hash not in duplicates:
            duplicates[file_hash] = []

        duplicates[file_hash].append(str(file))

total_wasted = 0
duplicate_groups = 0

for file_hash, files in duplicates.items():
    if len(files) > 1:
        duplicate_groups += 1
        duplicate_size = 0

        for file in files[1:]:
            duplicate_size += Path(file).stat().st_size

        total_wasted += duplicate_size

        print("\nDuplicate group:")
        for file in files:
            print(file)


        print("Wasted space:", format_size(duplicate_size))    



print("\nDuplicate groups found:", duplicate_groups)
print("Total wasted storage:", format_size(total_wasted))
