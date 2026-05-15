from ultralytics import YOLO
import csv
from pathlib import Path

model = YOLO('runs/detect/train-4/weights/best.pt')
test_dir = Path('test/images')
output_path = Path('submission.csv')

image_paths = sorted([p for p in test_dir.iterdir() if p.is_file()])

with output_path.open('w', encoding='utf-8', newline='') as handle:
    writer = csv.DictWriter(
        handle,
        fieldnames=['image_id', 'class_id', 'x_center', 'y_center', 'width', 'height', 'confidence'],
    )
    writer.writeheader()
    
    for i, image_path in enumerate(image_paths):
        results = model.predict(source=str(image_path), conf=0.001, save=False, verbose=False)
        
        image_id = image_path.name
        
        for result in results:
            if result.boxes is None:
                continue
            for box in result.boxes:
                x_center, y_center, width, height = box.xywhn[0].tolist()
                writer.writerow({
                    'image_id': image_id,
                    'class_id': int(box.cls[0].item()),
                    'x_center': x_center,
                    'y_center': y_center,
                    'width': width,
                    'height': height,
                    'confidence': float(box.conf[0].item()),
                })

print('Done! Submission file created with real model predictions.')