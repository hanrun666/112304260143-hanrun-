# 交通标志检测实验

## 项目简介
本项目使用 YOLOv8 模型完成交通标志目标检测任务。

## 项目结构
```
├── code/          # 代码文件
│   ├── train.py          # 训练脚本
│   ├── baseline_infer.py # 推理脚本
│   ├── predict.py        # 预测脚本
│   └── data.yaml         # 数据配置文件
├── report/        # 实验报告
│   └── 第四次实验报告模板.md
├── results/       # 实验结果
│   ├── train_loss.png     # 训练损失曲线
│   └── confusion_matrix.png # 混淆矩阵
├── submission.csv # 提交文件
└── README.md
```

## 数据集
- 训练集：包含各类交通标志图像
- 验证集：用于模型验证
- 测试集：用于最终提交

## 模型
- 模型名称：YOLOv8n (nano)
- 训练轮数：50 epochs
- 图像尺寸：640x640
- 优化器：AdamW

## 训练结果
- mAP50：0.94
- 模型权重：runs/detect/train-4/weights/best.pt

## 使用说明

### 训练
```bash
yolo train data=data.yaml model=yolov8n.pt epochs=50 batch=8 imgsz=640
```

### 推理
```bash
python predict.py
```

## 实验报告
详细实验报告请查看：[第四次实验报告模板.md](report/第四次实验报告模板.md)

## 提交文件
提交文件格式：`submission.csv`
包含列：image_id, class_id, x_center, y_center, width, height, confidence