# Kyoto Navi Scraper

京都観光情報サイト「Kyoto.travel」の記事をスクレイピングし、RAG（Retrieval-Augmented Generation）用のデータセットを作成するツールです。

## 概要

- **対象サイト**: `plus.kyoto.travel/archive`
- **収集データ**: タイトル、URL、日付、カテゴリ、サムネイル画像URL、記事本文
- **出力形式**: SQLite、JSON、テキストファイル

## セットアップ

```bash
# 仮想環境の作成と有効化
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 依存パッケージのインストール
pip install -r requirements.txt
```

## 使い方

### 1. 記事のスクレイピング

```bash
python scraper.py
```

Webサイトから記事を取得し、`data/data.db`（SQLite）に保存します。

### 2. データのエクスポート

```bash
# JSON形式で出力
python export_json.py

# 個別のテキストファイルとして出力
python export_txt_from_db.py
```

出力先は `rag_data/` フォルダです。

### 3. データベースの確認

```bash
python view_db.py
```

## ファイル構成

```
kyoto_navi_scraper/
├── scraper.py           # メインスクレイパー
├── export_json.py       # JSON形式でエクスポート
├── export_txt_from_db.py # テキストファイルでエクスポート
├── view_db.py           # DB確認ユーティリティ
├── requirements.txt     # 依存パッケージ
├── data/
│   └── data.db          # SQLiteデータベース
├── rag_data/
│   ├── kyoto_articles_simple.json
│   └── txt_articles/    # 個別記事のTXTファイル
└── venv/                # Python仮想環境
```

## 依存パッケージ

- `requests` - HTTPリクエスト
- `beautifulsoup4` / `lxml` - HTMLパース
- `fastapi` / `uvicorn` - API提供用
- `whoosh` - 全文検索エンジン

## 注意事項

- サーバー負荷軽減のため、記事取得間隔1.2秒、ページ間隔2秒の待機を設けています
- スクレイピングは対象サイトの利用規約を確認の上、適切にご利用ください

## 開発者

[小松慶太朗]
- Python / LLM / 自動化ツール
- スクレイピング
- Streamlit / Back-end
- 業務効率化ツールの開発
