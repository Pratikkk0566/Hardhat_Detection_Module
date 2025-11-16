from ultralytics import YOLO

# Load improved model (trained for 50 epochs)
model = YOLO("runs/detect/train_better/weights/best.pt")

# Run prediction
results = model.predict(source="abc.webp", show=True, save=True)

# Display confidence scores
print("\n" + "=" * 50)
print("DETECTION RESULTS")
print("=" * 50)

for r in results:
    boxes = r.boxes
    if len(boxes) > 0:
        print(f"\nTotal detections: {len(boxes)}")
        print("-" * 50)
        
        for i, box in enumerate(boxes):
            cls_id = int(box.cls[0].item())
            cls_name = model.names[cls_id]
            conf = box.conf[0].item()
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            
            print(f"\nObject {i+1}:")
            print(f"  Class: {cls_name}")
            print(f"  Confidence: {conf:.2%}")
            print(f"  Box: ({int(x1)}, {int(y1)}) to ({int(x2)}, {int(y2)})")
    else:
        print("\nNo objects detected")

print("\n" + "=" * 50)
