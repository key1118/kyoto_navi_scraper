# view_db.py
import sqlite3
import textwrap

conn = sqlite3.connect("data/data.db")
cur = conn.cursor()

print(f"{'ID':<3} {'タイトル':<12} {'内容'}")
print("=" * 80)
for id, title, content in cur.execute("SELECT id, title, date FROM articles ORDER BY date DESC"):
    title_wrapped = textwrap.fill(title, width=70)
    print(f"{id:<3} {title_wrapped:<102} {content}")
