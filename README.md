# News CMS

FastAPIとSQLiteを使用したシンプルなニュース管理システム（CMS）です。

## 機能

- 📰 ニュース一覧表示
- ✏️ ニュース作成
- 👁️ ニュース詳細表示
- 🔄 ニュース編集
- 🗑️ ニュース削除
- 🎨 モダンなUIデザイン

## 技術スタック

- **Backend**: FastAPI
- **Database**: SQLite
- **ORM**: SQLAlchemy
- **Template Engine**: Jinja2
- **Frontend**: HTML/CSS

## セットアップ

### 必要な環境

- Python 3.8以上

### インストール

1. リポジトリをクローン
```bash
git clone https://github.com/your-username/news-cms.git
cd news-cms
```

2. 依存パッケージをインストール
```bash
pip install -r requirements.txt
```

3. サーバーを起動
```bash
uvicorn app.main:app --reload
```

4. ブラウザでアクセス
```
http://127.0.0.1:8000
```

## 使用方法

1. **ニュース一覧**: `http://127.0.0.1:8000/news`
2. **新規作成**: `http://127.0.0.1:8000/news/create`
3. **詳細表示**: `http://127.0.0.1:8000/news/{id}`
4. **編集**: `http://127.0.0.1:8000/news/{id}/edit`

## プロジェクト構造

```
news-cms/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPIアプリケーション
│   ├── models.py        # データベースモデル
│   ├── schemas.py       # Pydanticスキーマ
│   ├── crud.py          # CRUD操作
│   └── database.py      # データベース設定
├── templates/           # Jinja2テンプレート
├── static/              # 静的ファイル（CSS）
├── requirements.txt     # 依存パッケージ
└── README.md
```

## デプロイ

### Renderで公開（無料）

1. [Render](https://render.com)にアカウント作成
2. GitHubアカウントを連携
3. 「New Web Service」を選択
4. GitHubリポジトリを選択
5. 設定：
   - **Name**: `news-cms`
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
6. 「Create Web Service」をクリック

### その他のデプロイオプション

- **Railway**: https://railway.app
- **Fly.io**: https://fly.io
- **PythonAnywhere**: https://www.pythonanywhere.com
- **Heroku**: https://www.heroku.com（有料）

## ライセンス

MIT License

