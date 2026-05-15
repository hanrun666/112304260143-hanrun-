# Git推送脚本 - 第四次实验
# 使用方法：在PowerShell中运行 .\push_to_github.ps1

# 设置远程仓库URL
$remoteUrl = "https://github.com/hanrun666/112304260143-hanrun-.git"

Write-Host "=== 配置Git远程仓库 ==="
git remote add origin $remoteUrl
git remote -v

Write-Host "`n=== 添加所有文件 ==="
git add .

Write-Host "`n=== 提交更改 ==="
git commit -m "第四次实验：交通标志检测完成

提交内容：
1. 代码文件 (code/)
   - train.py - 训练脚本
   - baseline_infer.py - 推理脚本
   - predict.py - 预测脚本
   - data.yaml - 数据配置文件

2. 实验报告 (report/)
   - 第四次实验报告模板.md

3. 实验结果 (results/)
   - train_loss.png - 训练损失曲线
   - confusion_matrix.png - 混淆矩阵

4. README.md - 项目说明文档

实验结果：
- 模型：YOLOv8n
- 训练轮数：50 epochs
- mAP50：0.94"

Write-Host "`n=== 推送到GitHub ==="
git push -u origin main

Write-Host "`n=== 推送完成 ==="