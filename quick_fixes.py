from pathlib import Path
import shutil

root = Path("frontend/src")

replacements = {
    "Noma’lum had soni": "Noma’lum had",
    "Noma'lum had soni": "Noma’lum had",
    "Noma`lum had soni": "Noma’lum had",
    "Nechchi": "Necha",
    "nechchi": "necha",
    "NECHCHI": "NECHA",
}

changed_files = 0
total = 0

for file in root.rglob("*"):
    if not file.is_file() or file.suffix not in {".js", ".jsx", ".ts", ".tsx", ".json", ".css"}:
        continue

    original = file.read_text(encoding="utf-8")
    updated = original

    for old, new in replacements.items():
        count = updated.count(old)
        total += count
        updated = updated.replace(old, new)

    if updated != original:
        shutil.copy2(file, file.with_suffix(file.suffix + ".backup"))
        file.write_text(updated, encoding="utf-8")
        changed_files += 1
        print("O'zgartirildi:", file)

print("\nTayyor!")
print("O'zgargan fayllar:", changed_files)
print("Almashtirilgan matnlar:", total)
print("Backup fayllar ham yaratildi.")
