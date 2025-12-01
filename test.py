# scraper.py
import requests
from bs4 import BeautifulSoup

URL = "https://plus.kyoto.travel/archive"

def fetch_top_page():
    print("📡 京都観光Navi トップページにアクセス中...")
    res = requests.get(URL)
    res.raise_for_status()  # エラー時に例外発生
    print("✅ ステータスコード:", res.status_code)

    # BeautifulSoupでHTMLを解析
    soup = BeautifulSoup(res.text, "html.parser")

    # タイトルを表示して確認
    title = soup.title.get_text(strip=True)
    print("📰 ページタイトル:", title)

    # トップページの一部を抜粋表示
    print("\n=== HTMLの先頭200文字 ===")
    print(res.text)
    print("========================")

if __name__ == "__main__":
    fetch_top_page()
