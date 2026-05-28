print("Step 1: Importing Flask...")
from flask import Flask
print("OK: Flask imported")

print("\nStep 2: Importing other libraries...")
from PIL import Image
import torch
import torchvision.transforms as transforms
from torchvision.models import resnet18
import io
import os
print("OK: All libraries imported")

print("\nStep 3: Creating Flask app...")
app = Flask(__name__)
print("OK: Flask app created")

print("\nStep 4: Defining classes...")
CLASSES = ['有害垃圾', '可回收物', '厨余垃圾', '其他垃圾']
print("OK: Classes defined")

print("\nStep 5: Setting up transforms...")
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])
print("OK: Transforms set up")

print("\nStep 6: Loading model...")
try:
    model = resnet18(pretrained=True)
    num_ftrs = model.fc.in_features
    model.fc = torch.nn.Linear(num_ftrs, len(CLASSES))
    model.eval()
    print("OK: Model loaded successfully")
except Exception as e:
    print(f"ERROR loading model: {e}")
    import traceback
    traceback.print_exc()

print("\nAll tests completed!")
