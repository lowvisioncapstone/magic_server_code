import os
import shutil

# Paths
images_folder = "train/images"
labels_folder = "train/labels"
new_images_folder = "val/images"
new_labels_folder = "val/labels"

# Make sure destination folders exist
os.makedirs(new_images_folder, exist_ok=True)
os.makedirs(new_labels_folder, exist_ok=True)

# Get list of image files (keep filesystem order)
image_files = [f for f in os.listdir(images_folder) if f.endswith(".jpg")]

# Iterate and move every 6th image with its corresponding label
for index, img_file in enumerate(image_files, start=1):
    if index % 6 == 0:
        # Corresponding label file
        label_file = os.path.splitext(img_file)[0] + ".txt"

        # Full paths
        img_src = os.path.join(images_folder, img_file)
        img_dst = os.path.join(new_images_folder, img_file)
        label_src = os.path.join(labels_folder, label_file)
        label_dst = os.path.join(new_labels_folder, label_file)

        # Move both files if they exist
        if os.path.exists(img_src) and os.path.exists(label_src):
            shutil.move(img_src, img_dst)
            shutil.move(label_src, label_dst)
            # print(f"Moved: {img_file} and {label_file}")
        else:
            print(f"Skipped {img_file}: label file {label_file} not found")

print("Done!")
