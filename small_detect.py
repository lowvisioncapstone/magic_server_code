import torch

ckpt = torch.load('yolov5s.pt', map_location='cpu')
print(ckpt['model'].names)



# Path to trained model
model = torch.hub.load('ultralytics/yolov5', 'custom', path='yolov5s.pt') 
results = model('path/to/image.jpg') 
results.print()       # prints detected classes and confidence
results.show()        # shows image with bounding boxes
results.save()
df = results.pandas().xyxy[0]  # xmin, ymin, xmax, ymax, confidence, class, name
print(df)