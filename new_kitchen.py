
from roboflow import Roboflow
rf = Roboflow(api_key="gFsD10VHDpjbPKdbU38R")
project = rf.workspace("kitchenobjectdetection").project("kitchen-object-detection-acyvk")
version = project.version(1)
dataset = version.download("yolov5")
                