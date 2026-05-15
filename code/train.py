from ultralytics import YOLO

if __name__ == '__main__':
    model = YOLO('yolov8n.pt')
    
    results = model.train(
        data='data.yaml',
        epochs=50,
        imgsz=416,
        device='0',
        workers=0
    )