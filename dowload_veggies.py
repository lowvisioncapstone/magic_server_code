from roboflow import Roboflow
rf = Roboflow(api_key="gFsD10VHDpjbPKdbU38R")
project = rf.workspace("robouserflow").project("vegetablesv2")
version = project.version(5)
dataset = version.download("yolov5")