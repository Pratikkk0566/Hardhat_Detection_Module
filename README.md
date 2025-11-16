# Safety Detection System with YOLOv8

A real-time safety equipment detection system using YOLOv8 to detect hard hats and safety vests in images and videos.

## 🎯 Features

- **High Accuracy**: 99.5% mAP50, 80%+ confidence on detections
- **Real-time Detection**: Fast inference on GPU
- **Web Interface**: Interactive Streamlit app for easy testing
- **Production Ready**: Trained for 50 epochs with excellent performance

## 📊 Model Performance

| Class | Precision | Recall | mAP50 | mAP50-95 |
|-------|-----------|--------|-------|----------|
| Hardhat | 99.9% | 100% | 99.5% | 90.8% |
| Safety_West | 98.5% | 100% | 99.4% | 91.2% |
| **Overall** | **99.2%** | **100%** | **99.5%** | **91.0%** |

## 🚀 Quick Start

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd safety-detection
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Install PyTorch with CUDA (for GPU support):
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
```

### Usage

#### Option 1: Simple Detection Script
```bash
python YOLO.py
```

#### Option 2: Test Script
```bash
python test_detection.py
```

#### Option 3: Web Interface (Recommended)
```bash
streamlit run YOLO_1.py
```
Or double-click `run_webapp.bat`

Then open your browser at: http://localhost:8501

## 📁 Project Structure

```
safety-detection/
├── YOLO.py                 # Simple detection script
├── YOLO_1.py              # Streamlit web application
├── test_detection.py      # Testing script
├── dataset.yaml           # Dataset configuration
├── requirements.txt       # Python dependencies
├── yolov8.ipynb          # Training notebook
├── runs/detect/train_better/weights/
│   └── best.pt           # Trained model (80%+ confidence)
├── images/               # Training images
└── labels/               # Training labels
```

## 🎓 Training

The model was trained for 50 epochs on a custom dataset:
- **Training Images**: 1,050
- **Validation Images**: 113
- **Classes**: Hardhat, Safety_West
- **Training Time**: ~18 minutes on RTX 3050 6GB

To retrain or fine-tune:
```python
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
model.train(
    data="dataset.yaml",
    epochs=50,
    imgsz=640,
    batch=8
)
```

## 🖼️ Detection Classes

1. **Hardhat** - Safety hard hats
2. **Safety_West** - Safety vests

## 💻 System Requirements

### Minimum:
- Python 3.9+
- 8GB RAM
- CPU (slower inference)

### Recommended:
- Python 3.9+
- 16GB RAM
- NVIDIA GPU with 6GB+ VRAM
- CUDA 12.1+

## 📦 Dependencies

- ultralytics >= 8.0.0
- opencv-python >= 4.8.0
- pillow >= 10.0.0
- numpy >= 1.24.0
- pandas >= 2.0.0
- matplotlib >= 3.7.0
- streamlit >= 1.28.0
- torch >= 2.0.0
- torchvision >= 0.15.0

## 🎨 Web Interface Features

- Upload images (JPG, PNG, WEBP)
- Adjust confidence threshold
- View detection results with bounding boxes
- See detection statistics
- Class distribution charts
- Detailed detection table

## 📈 Results

**Before Training (3 epochs):**
- Hardhat: 37.72% confidence ❌
- Safety_West: 52.04% confidence ⚠️

**After Training (50 epochs):**
- Hardhat: 80.26% confidence ✅
- Overall mAP50: 99.5% ✅

## 🔧 Configuration

Edit `dataset.yaml` to modify dataset paths or classes:
```yaml
train: images/train/
val: images/val/
test: images/test/
nc: 2
names: ['Hardhat', 'Safety_West']
```

## 📝 Usage Examples

### Python Script
```python
from ultralytics import YOLO

# Load model
model = YOLO('runs/detect/train_better/weights/best.pt')

# Run detection
results = model.predict('image.jpg', save=True, conf=0.25)

# Process results
for r in results:
    boxes = r.boxes
    for box in boxes:
        cls_name = model.names[int(box.cls[0])]
        conf = box.conf[0].item()
        print(f"{cls_name}: {conf:.2%}")
```

## 🐛 Troubleshooting

**GPU not detected:**
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121
```

**Out of memory:**
- Reduce batch size in training
- Use smaller model (yolov8n instead of yolov8s)

**Low confidence:**
- Train for more epochs
- Add more training data
- Use data augmentation

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics)
- [Streamlit](https://streamlit.io/)

## 📞 Contact

For questions or issues, please open an issue on GitHub.

---

**Note**: The trained model (`best.pt`) is not included in the repository due to file size. You can train your own model using the provided notebook or contact for the pre-trained weights.
