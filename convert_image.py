from PIL import Image
import os

# Images folder
folder = "images"

# List all files in folder
files = os.listdir(folder)

# Loop through all files
for file in files:
    # Check if file is .avif
    if file.lower().endswith(".avif"):
        input_path = os.path.join(folder, file)
        output_name = os.path.splitext(file)[0] + ".jpg"
        output_path = os.path.join(folder, output_name)
        
        # Open image and convert
        img = Image.open(input_path)
        img = img.convert("RGB")
        img.save(output_path)
        
        print(f"Converted {file} → {output_name}")

print("All .avif images converted to .jpg successfully!")