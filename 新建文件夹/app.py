import sys
print("Starting app...")

from flask import Flask, request, jsonify, render_template
from PIL import Image
import torch
import torchvision.transforms as transforms
from torchvision.models import resnet18
import io
import os

print("Imports done")

app = Flask(__name__)

CLASSES = [
    '有害垃圾',
    '可回收物', 
    '厨余垃圾',
    '其他垃圾'
]

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
])

print("Loading model...")
model = resnet18(pretrained=True)
num_ftrs = model.fc.in_features
model.fc = torch.nn.Linear(num_ftrs, len(CLASSES))
model.eval()
print("Model loaded")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    try:
        image = Image.open(io.BytesIO(file.read())).convert('RGB')
        image = transform(image).unsqueeze(0)
        
        with torch.no_grad():
            outputs = model(image)
            _, pred = torch.max(outputs, 1)
            class_name = CLASSES[pred.item()]
            confidence = torch.nn.functional.softmax(outputs, dim=1)[0][pred.item()].item()
        
        return jsonify({
            'class': class_name,
            'confidence': round(confidence * 100, 2)
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Starting server on http://localhost:5000")
    app.run(debug=False, host='127.0.0.1', port=5000)