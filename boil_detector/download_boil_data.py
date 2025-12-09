
from roboflow import Roboflow
rf = Roboflow(api_key="gFsD10VHDpjbPKdbU38R")
project = rf.workspace("cravv-sense").project("boil-detect-2nf2e")
version = project.version(2)
dataset = version.download("yolov5")
                