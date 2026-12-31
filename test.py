import sys
import torch
import cv2
import ultralytics
import fastapi
import pymongo

print("=" * 45)
print("TRAFFICVISIONAI - ENVIRONMENT TEST")
print("=" * 45)

print("Python:", sys.version.split()[0])
print("Python Path:", sys.executable)

print("PyTorch:", torch.__version__)
print("OpenCV:", cv2.__version__)
print("YOLO:", ultralytics.__version__)
print("FastAPI:", fastapi.__version__)
print("PyMongo:", pymongo.version)

print("CUDA Available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))
else:
    print("GPU: Not available")

print("=" * 45)
print("ENVIRONMENT TEST COMPLETED!")