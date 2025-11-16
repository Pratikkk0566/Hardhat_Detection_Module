"""
Simple test script to verify YOLO detection is working
"""
from ultralytics import YOLO
import os

print("=" * 50)
print("Safety Detection System - Test Script")
print("=" * 50)

# Load improved model
print("\n1. Loading improved model (50 epochs)...")
try:
    model = YOLO("runs/detect/train_better/weights/best.pt")
    print("✓ Improved model loaded successfully!")
except Exception as e:
    print(f"✗ Error loading model: {e}")
    exit(1)

# Check if test image exists
test_image = "abc.webp"
if not os.path.exists(test_image):
    print(f"\n✗ Test image '{test_image}' not found!")
    print("Please ensure the image exists in the current directory.")
    exit(1)

print(f"\n2. Running detection on '{test_image}'...")
try:
    results = model.predict(source=test_image, save=True, conf=0.25)
    print("✓ Detection completed!")
    
    # Display results
    for r in results:
        boxes = r.boxes
        print(f"\n3. Detection Results:")
        print(f"   - Total detections: {len(boxes)}")
        
        if len(boxes) > 0:
            class_names = model.names
            for i, box in enumerate(boxes):
                cls_id = int(box.cls[0].item())
                cls_name = class_names[cls_id]
                conf = box.conf[0].item()
                print(f"   - Object {i+1}: {cls_name} (confidence: {conf:.2f})")
        else:
            print("   - No objects detected")
            
        print(f"\n✓ Results saved to: {r.save_dir}")
        
except Exception as e:
    print(f"✗ Error during detection: {e}")
    exit(1)

print("\n" + "=" * 50)
print("Test completed successfully!")
print("=" * 50)
