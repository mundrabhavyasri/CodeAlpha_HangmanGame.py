
# CodeAlpha Task 3: File Automation

print("================================")
print("       FILE AUTOMATION")
print("================================")

# Source folder files
source_folder = [
    "image1.jpg",
    "document.pdf",
    "image2.jpg",
    "photo.png",
    "image3.jpg",
    "notes.txt"
]

# Destination folder
destination_folder = []

print("\nFiles in Source Folder:")
for file in source_folder:
    print(file)

# Move JPG files
for file in source_folder[:]:
    if file.lower().endswith(".jpg"):
        destination_folder.append(file)
        source_folder.remove(file)
        print(file, "moved successfully!")

print("\n================================")
print("       AUTOMATION REPORT")
print("================================")

print("Total JPG files moved:", len(destination_folder))

print("\nDestination Folder:")
for file in destination_folder:
    print(file)

print("\nRemaining Source Files:")
for file in source_folder:
    print(file)

print("\nTask completed successfully!")
