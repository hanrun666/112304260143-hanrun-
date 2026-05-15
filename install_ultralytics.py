import urllib.request
import zipfile
import os

# 下载ultralytics源码
url = "https://github.com/ultralytics/ultralytics/archive/refs/tags/v8.2.89.zip"
urllib.request.urlretrieve(url, "ultralytics.zip")

# 解压
with zipfile.ZipFile("ultralytics.zip", 'r') as zip_ref:
    zip_ref.extractall(".")

# 复制到site-packages
import shutil
src_dir = "ultralytics-8.2.89/ultralytics"
dst_dir = r"C:\Users\hr666\AppData\Local\Programs\Python\Python311\Lib\site-packages\ultralytics"
if os.path.exists(dst_dir):
    shutil.rmtree(dst_dir)
shutil.copytree(src_dir, dst_dir)

print("Ultralytics installed successfully!")