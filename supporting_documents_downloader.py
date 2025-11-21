import os
import shutil
from pathlib import Path
 
# Paths to: the list of OS, folder on shared disc and the destination where OS will be copied
os_list_path = r"path_to_the_list_with_supporting_documents_numbers_taken_from_erp"
src_dirs = r"path_to_the_folder_with_supporting_documents_on_shared_drive"
dst_dir = r"path_to_the_destination_folder"
 
# This line create destination folder if it doesn’t exist
os.makedirs(dst_dir, exist_ok=True)
 
# Code loads OS numbers
print("📄 Loading OS number list...")
with open(os_list_path, encoding="utf-8") as f:
    os_numbers = [line.strip() for line in f if line.strip()]
print(f"✅ Loaded {len(os_numbers)} OS numbers.")
 
# Code scans all files (any type)
print("📂 Scanning folders for all files...")
all_files = []
for src in src_dirs:
    print(f"🔍 Scanning: {src}")
    for root, _, files in os.walk(src):
        for file in files:
            all_files.append(Path(root) / file)
print(f"✅ Found {len(all_files)} total files.")
 
# Code prepares summary trackers, which shows how many OS were downloaded, which OS were not found, and for which OS the code has downloaded multiple files
copied_count = 0
not_found_os = []
multiple_files_os = []
 
# Code matches and copies files
print("🗂️ Starting matching and copying...")
for i, number in enumerate(os_numbers, start=1):
    print(f"{i}/{len(os_numbers)} ➜ Checking OS: {number}")
    matched_files = [f for f in all_files if number.lower() in f.name.lower()]
    if matched_files:
        for match in matched_files:
            shutil.copy(match, dst_dir)
        copied_count += 1
        if len(matched_files) > 1:
            multiple_files_os.append((number, len(matched_files)))
        print(f"✔️ Copied {len(matched_files)} files for OS: {number}")
    else:
        not_found_os.append(number)
        print(f"⚠️ Not found: {number}")
 
# Code prints previously mentioned summary trackers
print("\n📊 Summary:")
print(f"🔢 Total OS numbers processed: {len(os_numbers)}")
print(f"✅ OS numbers with at least one file copied: {copied_count}")
print(f"⚠️ OS numbers with no matching files: {len(not_found_os)}")
print(f"📦 OS numbers with multiple files copied: {len(multiple_files_os)}")
 
if not_found_os:
    print("\n❌ OS numbers not found:")
    for osn in not_found_os:
        print(f" - {osn}")
 
if multiple_files_os:
    print("\n📁 OS numbers with multiple files:")
    for osn, count in multiple_files_os:
        print(f" - {osn}: {count} files")

