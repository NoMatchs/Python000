import os
from datetime import datetime

folder = "python001"
os.makedirs(folder, exist_ok=True)

prefix = "note"
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

for i in range(1, 11):
    filename = f"{prefix}_{timestamp}_{i:02d}.txt"
    path = os.path.join(folder, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"文件名：{filename}\b创建时间：{datetime.now()}\n")

print(f"已在 {os.path.abspath(folder)} 创建10个文件")
