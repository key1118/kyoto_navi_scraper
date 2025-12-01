import requests
from bs4 import BeautifulSoup
import sqlite3
import time
import re

BASE_URL = "https://plus.kyoto.travel/archive"

# --- SQLite初期化 ---
conn = sqlite3.connect("data/data.db")
conn.execute("""
CREATE TABLE IF NOT EXISTS articles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    url TEXT UNIQUE,
    date TEXT,
    categories TEXT,
    image_url TEXT,
    content TEXT
)
""")

def fetch_page_articles(page: int):
    """指定ページのアーカイブ記事一覧を取得"""
    url = f"{BASE_URL}?page={page}"
    print(f"📄 ページ {page} を取得中... ({url})")

    res = requests.get(url)
    if res.status_code != 200:
        print(f"⚠️ ページ{page} の取得に失敗（status={res.status_code}）")
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    items = soup.select("section.archive-entry")
    if not items:
        return []

    articles = []
    for item in items:
        title_tag = item.select_one(".entry-title-link")
        if not title_tag:
            continue

        title = title_tag.get_text(strip=True)
        url = title_tag["href"]
        date_tag = item.select_one(".archive-date time")
        date = date_tag.get_text(strip=True) if date_tag else ""
        categories = ", ".join([c.get_text(strip=True) for c in item.select(".archive-category-link")])

        # サムネ画像URL抽出
        image_url = ""
        img_div = item.select_one(".entry-thumb")
        if img_div and "background-image" in img_div.get("style", ""):
            m = re.search(r"url\\('(.*?)'\\)", img_div["style"])
            if m:
                image_url = m.group(1)

        articles.append((title, url, date, categories, image_url))

    print(f"✅ ページ{page}: {len(articles)}件取得")
    return articles


def fetch_article_body(url):
    """記事ページにアクセスして本文を取得"""
    try:
        res = requests.get(url)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, "html.parser")

        content_div = soup.select_one(".entry-content")
        if not content_div:
            return ""
        text = content_div.get_text(separator="\n", strip=True)
        return text
    except Exception as e:
        print(f"⚠️ 本文取得失敗: {url} ({e})")
        return ""


def save_articles(articles):
    """記事をDBに保存（重複はスキップ）"""
    cur = conn.cursor()
    count = 0
    for title, url, date, categories, image_url in articles:
        # 既に存在チェック
        cur.execute("SELECT 1 FROM articles WHERE url = ?", (url,))
        if cur.fetchone():
            continue

        content = fetch_article_body(url)
        time.sleep(1.2)  # サーバー負荷軽減

        try:
            cur.execute(
                "INSERT INTO articles (title, url, date, categories, image_url, content) VALUES (?, ?, ?, ?, ?, ?)",
                (title, url, date, categories, image_url, content)
            )
            count += 1
        except sqlite3.IntegrityError:
            continue

    conn.commit()
    print(f"💾 新規保存: {count}件")


def crawl_all_pages(max_pages=100):
    """全ページを順にクロール"""
    page = 1
    total_articles = 0

    while page <= max_pages:
        articles = fetch_page_articles(page)
        if not articles:
            print(f"📭 ページ{page} に記事が見つからなかったため終了。")
            break

        save_articles(articles)
        total_articles += len(articles)
        page += 1
        time.sleep(2)  # ページ間の待機

    print(f"🎉 全ページクロール完了。合計 {total_articles} 件処理しました。")


if __name__ == "__main__":
    crawl_all_pages()
    print("✅ スクレイピング完了。データは data/data.db に保存されました。")


