from pathlib import Path

folder = Path("Python002")
folder.mkdir(exist_ok=True)

for i in range(1, 11):
    file_path = folder / f"file_{i}.py"
    file_path.write_text(f"This is {i} file\n", encoding="utf-8")

print(f"Finish, Created in total {len(list(folder.glob('*.txt')))} txt files")
