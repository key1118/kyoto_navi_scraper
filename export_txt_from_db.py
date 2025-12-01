# export_txt_from_db.py
import sqlite3
from pathlib import Path

DB_PATH = Path("data/data.db")
OUTPUT_DIR = Path("rag_data/txt_articles")

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
cur.execute("SELECT id, title, content FROM articles WHERE content != ''")
rows = cur.fetchall()

for i, (id_, title, content) in enumerate(rows, start=1):
    if not content.strip():
        continue

    # ファイル名を安全に生成
    safe_title = "".join(c for c in title if c.isalnum() or c in (" ", "　", "_", "-"))
    if len(safe_title) > 40:
        safe_title = safe_title[:40]
    filename = f"{i:04d}_{safe_title}.txt"

    # 書き出し
    with open(OUTPUT_DIR / filename, "w", encoding="utf-8") as f:
        f.write(f"タイトル: {title}\n\n{content.strip()}\n")

print(f"✅ {len(rows)} 件の記事をTXT形式で出力しました！")
print(f"📂 出力先: {OUTPUT_DIR.resolve()}")
