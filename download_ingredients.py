from roboflow import Roboflow
rf = Roboflow(api_key="gFsD10VHDpjbPKdbU38R")
project = rf.workspace("groceries-od").project("recipe-ingredients-cn-bpkvk-es8pm-xgfdf-26wc9")
version = project.version(5)
dataset = version.download("yolov5")
