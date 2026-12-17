import os
import shutil
from pathlib import Path
from datetime import datetime

DOWNLOAD_DIR = Path.home() / "D:/Obsidian Vault/Book"  # 默认下载目录，可改成你自己的

# 分类规则：文件夹名 -> 扩展名集合
RULES = {
    "图片": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".webp", ".svg"},
    "Book": {".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".txt", ".md"},
    "压缩包": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "视频": {".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv"},
    "音频": {".mp3", ".wav", ".flac", ".aac", ".ogg"},
    "安装包": {".exe", ".msi", ".dmg", ".pkg"},
    "代码": {".py", ".js", ".html", ".css", ".json", ".xml", ".yaml", ".yml"},
    "其他": set(),  # 兜底
}


def get_category(suffix: str) -> str:
    suffix = suffix.lower()
    for folder, exts in RULES.items():
        if suffix in exts:
            return folder
    return "其他"


def unique_dest(dest: Path) -> Path:
    """如果目标文件已存在，自动加 (1)(2)... 避免覆盖"""
    if not dest.exists():
        return dest
    stem, suffix = dest.stem, dest.suffix
    i = 1
    while True:
        candidate = dest.with_name(f"{stem} ({i}){suffix}")
        if not candidate.exists():
            return candidate
        i += 1


def organize(download_dir: Path, dry_run=False):
    if not download_dir.exists():
        print(f"目录不存在: {download_dir}")
        return

    moved, skipped = 0, 0
    for item in download_dir.iterdir():
        if not item.is_file():
            continue

        # 跳过临时文件/正在下载的文件
        if item.suffix.lower() in {
            ".tmp",
            ".crdownload",
            ".part",
        } or item.name.startswith("~"):
            skipped += 1
            continue

        category = get_category(item.suffix)
        target_dir = download_dir / category
        target_dir.mkdir(exist_ok=True)
        dest = unique_dest(target_dir / item.name)

        if dry_run:
            print(f"[预览] {item.name} -> {dest}")
        else:
            shutil.move(str(item), str(dest))
            print(f"移动: {item.name} -> {category}/")
        moved += 1

    print(f"完成：移动 {moved} 个，跳过 {skipped} 个")


if __name__ == "__main__":
    organize(DOWNLOAD_DIR, dry_run=False)  # 先改 True 预览
