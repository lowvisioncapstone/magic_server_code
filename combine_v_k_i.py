import os
import shutil

# === Configuration ===
# source_folder = 'new_veggies/train/images'    
# destination_folder = 'new_kitchen_obj/train/images'  

#source: ../datasets/kitchen_veggies, and Recipe-Ingredients-CN-5
#destination: ../datasets/oct25_dataset

source_folder = 'Recipe-Ingredients-CN-5/train/images'    
destination_folder = '../datasets/oct25_dataset/train/images'  

# Create destination folder if it doesn't exist
# os.makedirs(destination_folder, exist_ok=True)

# Move each file
for filename in os.listdir(source_folder):
    source_path = os.path.join(source_folder, filename)
    destination_path = os.path.join(destination_folder, filename)

    if os.path.isfile(source_path):
        shutil.copy2(source_path, destination_path)
        # print(f"Copied: {filename}")

print("All files copied.")
