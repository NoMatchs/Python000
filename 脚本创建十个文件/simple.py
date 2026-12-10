import os

folder = "Python000"

os.makedirs(folder, exist_ok=True)

for i in range(1, 11):
    path = os.path.join(folder, f"file_{i}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"这是第 {i} 个文件\n")
