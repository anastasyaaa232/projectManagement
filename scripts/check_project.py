import os

def check_project():
folders = [“docs”, “tests”, “scripts”]

print("Проверка структуры проекта")
print("-" * 30)
for folder in folders:
    if os.path.isdir(folder):
        print(f"[OK] Папка {folder} найдена")
    else:
        print(f"[ОШИБКА] Папка {folder} отсутствует")
files = [
    "README.md",
    ".gitignore",
    "docs/project_description.md",
    "docs/installation_guide.md",
    "docs/analysis.md",
    "tests/test_cases.md",
    "scripts/check_project.py"
]
for file in files:
    if os.path.isfile(file):
        print(f"[OK] Файл {file} найден")
    else:
        print(f"[ОШИБКА] Файл {file} отсутствует")
print("-" * 30)
print("Проверка завершена.")

if name == “main”:
check_project()