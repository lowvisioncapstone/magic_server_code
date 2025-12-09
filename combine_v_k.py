import os
import shutil

# === Configuration ===
# source_folder = 'new_veggies/train/images'    
# destination_folder = 'new_kitchen_obj/train/images'  


source_folder = 'new_veggies/train/modified_labels'    
destination_folder = 'new_kitchen_obj/train/labels'  

# Create destination folder if it doesn't exist
# os.makedirs(destination_folder, exist_ok=True)

# Move each file
for filename in os.listdir(source_folder):
    source_path = os.path.join(source_folder, filename)
    destination_path = os.path.join(destination_folder, filename)

    if os.path.isfile(source_path):
        shutil.copy2(source_path, destination_path)
        print(f"Copied: {filename}")

print("All files copied.")
