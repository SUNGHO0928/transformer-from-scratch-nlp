import json
import os

# 처리할 노트북 파일 경로
notebook_path = "MiniTransformer_for_sentiment.ipynb"
backup_path = notebook_path.replace(".ipynb", "_backup.ipynb")

# 1. 원본 백업
os.rename(notebook_path, backup_path)
print(f"Backup created: {backup_path}")

# 2. 노트북 열기
with open(backup_path, "r", encoding="utf-8") as f:
    notebook = json.load(f)

# 3. metadata.widgets 제거
for cell in notebook.get("cells", []):
    if "metadata" in cell and "widgets" in cell["metadata"]:
        del cell["metadata"]["widgets"]

# 4. 파일 저장
with open(notebook_path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=1, ensure_ascii=False)

print(f"metadata.widgets removed. Clean notebook saved: {notebook_path}")