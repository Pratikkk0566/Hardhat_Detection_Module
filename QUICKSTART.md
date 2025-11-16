# Quick Start Guide

## ✅ System Ready!

Your safety detection system is fully configured and ready to use.

## 🎯 What's Installed

All dependencies are installed:
- Python 3.9.8
- ultralytics 8.3.214
- opencv-python 4.11.0.86
- streamlit 1.50.0
- torch 2.8.0
- And all other required packages

## 🚀 Run Your First Detection

### Test 1: Simple Detection
```bash
python test_detection.py
```
This will detect objects in `abc.webp` and show results.

### Test 2: Basic Script
```bash
python YOLO.py
```
Runs detection and displays the image with bounding boxes.

### Test 3: Web Application
```bash
streamlit run YOLO_1.py
```
Opens a browser with an interactive web interface at http://localhost:8501

## 📸 Using the Streamlit App

1. Run: `streamlit run YOLO_1.py`
2. Upload an image (JPG, PNG, or WEBP)
3. Adjust confidence threshold if needed (sidebar)
4. Click "Run Detection"
5. View results with:
   - Detected image with bounding boxes
   - Detection statistics
   - Class distribution chart
   - Detailed detection table

## 🎨 Customization

### Change Detection Image (YOLO.py)
Edit line 5 in `YOLO.py`:
```python
model.predict(source="your_image.jpg", show=True, save=True)
```

### Adjust Confidence Threshold
In Streamlit app: Use the sidebar slider
In scripts: Add `conf=0.5` parameter:
```python
model.predict(source="image.jpg", conf=0.5)
```

## 📁 Output Location

Detection results are saved in:
```
runs/detect/predict*/
```

Each run creates a new folder with:
- Annotated images
- Detection labels (if save_txt=True)

## 🔍 Model Details

- **Model**: YOLOv8 (best.pt)
- **Classes**: Hardhat, Safety_West
- **Input Size**: 640x640
- **Format**: PyTorch (.pt)

## 💡 Tips

1. For better accuracy, use images with good lighting
2. Adjust confidence threshold based on your needs:
   - Lower (0.1-0.3): More detections, may include false positives
   - Higher (0.5-0.9): Fewer but more confident detections
3. The model works best on images similar to training data

## 🐛 Troubleshooting

If you encounter issues:

1. **Model not found**: Ensure `best.pt` is in the current directory
2. **Image not found**: Check the image path is correct
3. **Out of memory**: Reduce batch size or image size
4. **Streamlit won't start**: Check if port 8501 is available

## 📞 Need Help?

Check the main README.md for more detailed information.
