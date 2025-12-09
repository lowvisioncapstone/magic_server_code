import os
 
# source = '../datasets/kitchen-object-detection-1/val/labels/'
source = '../datasets/vegetables/valid/labels/'
destination = '../datasets/kitchen_veggies/val/labels'
 
# gather all files
allfiles = os.listdir(source)
 
# iterate on all files to move them to destination folder
for f in allfiles:
    src_path = os.path.join(source, f)
    dst_path = os.path.join(destination, f)
    os.rename(src_path, dst_path)