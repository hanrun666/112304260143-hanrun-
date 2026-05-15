import sys

# 在导入torch之前修复asyncio问题
import asyncio
import types

# 创建一个假的_overlapped模块
fake_overlapped = types.ModuleType('_overlapped')
fake_overlapped.Overlapped = type('Overlapped', (), {
    'WSARecv': lambda *args, **kwargs: None,
    'WSARecvInto': lambda *args, **kwargs: None,
    'WSARecvFrom': lambda *args, **kwargs: None,
    'WSARecvFromInto': lambda *args, **kwargs: None,
    'WSASend': lambda *args, **kwargs: None,
    'WSASendTo': lambda *args, **kwargs: None,
    'AcceptEx': lambda *args, **kwargs: None,
    'ConnectEx': lambda *args, **kwargs: None,
    'BindLocal': lambda *args, **kwargs: None,
    'WSAConnect': lambda *args, **kwargs: None,
    'TransmitFile': lambda *args, **kwargs: None,
    'ConnectNamedPipe': lambda *args, **kwargs: None,
    'ConnectPipe': lambda *args, **kwargs: None,
    'RegisterWaitWithQueue': lambda *args, **kwargs: None,
    'GetQueuedCompletionStatus': lambda *args, **kwargs: None,
    'CreateIoCompletionPort': lambda *args, **kwargs: None,
    'getresult': lambda self: None,
    'address': 0,
    'pending': False,
})
fake_overlapped.NULL = 0
fake_overlapped.ERROR_NETNAME_DELETED = 64
fake_overlapped.ERROR_OPERATION_ABORTED = 995
fake_overlapped.ERROR_PORT_UNREACHABLE = 10045
fake_overlapped.ERROR_PIPE_BUSY = 231
fake_overlapped.SO_UPDATE_ACCEPT_CONTEXT = 28
fake_overlapped.SO_UPDATE_CONNECT_CONTEXT = 27
fake_overlapped.INVALID_HANDLE_VALUE = -1

# 将假模块注入到sys.modules
sys.modules['_overlapped'] = fake_overlapped

# 现在可以安全地导入torch和ultralytics了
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