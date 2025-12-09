import os
#new file as of 10.14.25 for the "recipe-ingredients-cn dataset for changing the labels there

# === Configuration ===
folder_path = '../datasets/oct25_dataset/val/labels'  #path #todo: do the same for the val
new_number = 999                     # num
# output_suffix = '_modified'          # Suffix for the new files
output_path = '../datasets/oct25_dataset/val/modified_labels'

# === Processing Files ===
for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)

    if os.path.isfile(file_path):
        with open(file_path, 'r') as original_file:
            lines = original_file.readlines()

        modified_lines = []
        for line in lines:
            space_index = line.find(' ')
            
            parts = line.strip().split(' ', 1)
            
            if parts[0].isdigit():
                new_number = parts[0]
                if parts[0] == 54: #onion
                    new_number = 22                    
                if parts[0] == 64: #(tomato)
                    new_number = 24
                    
                # new_number = int(parts[0]) + 26
                modified_line = f"{new_number}{line[space_index:]}"
                # modified_line = f"{new_number} {parts[1]}\n"
                modified_lines.append(modified_line)
            else:
                # If line doesn't match expected format, keep it as-is
                modified_lines.append(line)

        # Write to new file
        # new_filename = f"{os.path.splitext(filename)[0]}{output_suffix}{os.path.splitext(filename)[1]}"
        new_file_path = os.path.join(output_path, filename)

        with open(new_file_path, 'w') as new_file:
            new_file.writelines(modified_lines)

print("Processing complete.")
