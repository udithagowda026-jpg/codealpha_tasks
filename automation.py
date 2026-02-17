import os
import shutil

# -----------------------------
# STEP 1: Define folder names
# -----------------------------
source_folder = "source_images"        # Folder where images already exist
destination_folder = "jpg_images"      # Folder where files will be moved

print("🔍 Starting image file automation task...")

# ---------------------------------------------
# STEP 2: Check if source folder exists
# ---------------------------------------------
if not os.path.exists(source_folder):
    print(f"❌ Source folder '{source_folder}' does not exist.")
    print("Please create the folder and add image files (.jpg/.jpeg/.png).")
    exit()

# ------------------------------------------------
# STEP 3: Create destination folder if not present
# ------------------------------------------------
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)
    print(f"📁 Created destination folder: {destination_folder}")
else:
    print(f"📁 Destination folder already exists: {destination_folder}")

# ---------------------------------------------
# STEP 4: Initialize counter
# ---------------------------------------------
moved_files_count = 0

# ---------------------------------------------
# STEP 5: Loop through files in source folder
# ---------------------------------------------
for file_name in os.listdir(source_folder):

    # Create full file path
    source_path = os.path.join(source_folder, file_name)

    # Check if it is a file and has an image extension
    if os.path.isfile(source_path) and file_name.lower().endswith((".jpg", ".jpeg", ".png")):

        destination_path = os.path.join(destination_folder, file_name)

        # Move the file
        shutil.move(source_path, destination_path)

        moved_files_count += 1
        print(f"✅ Moved: {file_name}")

# ---------------------------------------------
# STEP 6: Final result message
# ---------------------------------------------
if moved_files_count == 0:
    print("⚠️ No image files found to move.")
else:
    print(f"\n🎉 Successfully moved {moved_files_count} image file(s).")

print("✔️ Task automation completed.")