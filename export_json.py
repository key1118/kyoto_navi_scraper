# export_json_simple.py
import sqlite3
import json
from pathlib import Path

DB_PATH = Path("data/data.db")
OUTPUT_PATH = Path("rag_data/kyoto_articles_simple.json")

# 出力先フォルダを確実に作成
OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

# SQLiteからデータ取得
conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()
cur.execute("SELECT title, content FROM articles WHERE content != ''")
rows = cur.fetchall()

# JSON形式で整形
data = [{"title": title, "content": content} for title, content in rows]

# JSON出力
with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"✅ JSON出力完了: {OUTPUT_PATH}（{len(data)}件）")
