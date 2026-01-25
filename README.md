# Discord Webhook Links Poster

Discord Webhookを使用して公式リンクをまとめて投稿するPythonスクリプトです。

## 機能

- Discord Webhookを使用してembedメッセージを投稿
- 環境変数ファイル（`.env`）で認証情報を管理
- 設定ファイル（`.config`）でリンク情報を管理
- リンクを追加・編集する際はコードを変更する必要がありません

## 必要要件

- Python 3.7以上
- pip

## セットアップ

### 1. リポジトリをクローン

```bash
git clone <repository-url>
cd test_discors_webhook
```

### 2. 依存関係をインストール

```bash
pip install -r requirements.txt
```

### 3. 環境変数を設定

環境変数の設定方法は2つあります。**システム環境変数が優先**されます。

#### 方法1: システム環境変数（推奨・本番環境向け）

**Windows (PowerShell):**
```powershell
$env:DISCORD_WEBHOOK_URL="https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_WEBHOOK_TOKEN"
$env:DISCORD_CHANNEL_URL="https://discord.com/channels/YOUR_SERVER_ID/YOUR_CHANNEL_ID"
```

**Windows (コマンドプロンプト):**
```cmd
set DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_WEBHOOK_TOKEN
set DISCORD_CHANNEL_URL=https://discord.com/channels/YOUR_SERVER_ID/YOUR_CHANNEL_ID
```

**Linux / macOS:**
```bash
export DISCORD_WEBHOOK_URL="https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_WEBHOOK_TOKEN"
export DISCORD_CHANNEL_URL="https://discord.com/channels/YOUR_SERVER_ID/YOUR_CHANNEL_ID"
```

#### 方法2: .envファイル（開発環境向け）

`example.env`を`.env`にコピーして編集します。

```bash
cp example.env .env
```

`.env`ファイルを開いて、Discord WebhookのURLを設定してください。

```env
DISCORD_WEBHOOK_URL=https://discord.com/api/webhooks/YOUR_WEBHOOK_ID/YOUR_WEBHOOK_TOKEN
DISCORD_CHANNEL_URL=https://discord.com/channels/YOUR_SERVER_ID/YOUR_CHANNEL_ID
```

**注意:** システム環境変数が設定されている場合、`.env`ファイルの値は無視されます。

#### Discord Webhook URLの取得方法

1. Discordサーバーの設定を開く
2. 「連携サービス」→「ウェブフック」を選択
3. 「新しいウェブフック」をクリック
4. ウェブフックの名前とチャンネルを設定
5. 「ウェブフックURLをコピー」をクリック

### 4. 設定ファイルを編集

`example.config`を`.config`にコピーして編集します。

```bash
cp example.config .config
```

`.config`ファイルを開いて、投稿したいリンク情報を設定してください。

```json
{
  "username": "公式リンク",
  "embed": {
    "title": "公式リンクまとめ",
    "description": "各種SNSやサービスのリンクです",
    "color": 5814783
  },
  "links": [
    {
      "name": "YouTube",
      "url": "https://www.youtube.com/@example"
    },
    {
      "name": "X (Twitter)",
      "url": "https://x.com/example"
    },
    {
      "name": "マシュマロ",
      "url": "https://marshmallow-qa.com/example"
    },
    {
      "name": "Booth",
      "url": "https://example.booth.pm/"
    }
  ]
}
```

#### 設定項目の説明

- `username`: Webhook投稿時の表示名
- `embed.title`: embedのタイトル
- `embed.description`: embedの説明文
- `embed.color`: embedの色（10進数）
- `links`: 表示するリンクのリスト
  - `name`: リンクの項目名
  - `url`: リンクURL

### 5. 実行

#### 方法1: コマンドラインから実行

**Windows (コマンドプロンプト):**
```cmd
python main.py
```

**Linux / macOS:**
```bash
python main.py
```

#### 方法2: バッチファイルから実行 (Windows)

`run.bat`をダブルクリックするだけで実行できます。

#### 実行結果

正常に実行されると、以下のメッセージが表示されます。

```
Status Code: 204
Message sent successfully!
```

## ファイル構成

```
.
├── main.py              # メインスクリプト
├── run.bat              # 実行用バッチファイル (Windows)
├── .env                 # 環境変数（Git管理外）
├── example.env          # 環境変数のサンプル
├── .config              # 設定ファイル（Git管理外）
├── example.config       # 設定ファイルのサンプル
├── requirements.txt     # 依存関係
├── .gitignore          # Git除外設定
├── LICENSE             # MITライセンス
└── README.md           # このファイル
```

## トラブルシューティング

### `ModuleNotFoundError: No module named 'dotenv'`

依存関係がインストールされていません。以下のコマンドを実行してください。

```bash
pip install -r requirements.txt
```

### `ValueError: DISCORD_WEBHOOK_URL is not set`

環境変数`DISCORD_WEBHOOK_URL`が設定されていません。システム環境変数または`.env`ファイルに設定してください。

### `FileNotFoundError: Configuration file '.config' not found`

`.config`ファイルが存在しません。`example.config`を`.config`にコピーして編集してください。

### `Status Code: 404`

Webhook URLが無効または削除されています。Discordの設定を確認してください。

### `Status Code: 400`

リクエストの形式が正しくありません。`.config`ファイルのJSON形式を確認してください。

## セキュリティ

### 環境変数の優先順位

このアプリケーションは以下の優先順位で環境変数を読み込みます:

1. **システム環境変数** (最優先)
2. `.env`ファイル

これにより、本番環境やCI/CD環境ではシステム環境変数を使用し、ローカル開発環境では`.env`ファイルを使用することができます。

### 機密情報の管理

- **絶対に`.env`や`.config`ファイルをGitにコミットしないでください**
- `.gitignore`でこれらのファイルは除外されています
- 代わりに`example.env`と`example.config`をテンプレートとして使用してください
- 本番環境ではシステム環境変数の使用を推奨します

### Webhook URLの取り扱い

Discord Webhook URLには以下の情報が含まれています:

- Webhook ID
- Webhook Token

この情報が漏洩すると、第三者があなたのDiscordチャンネルに投稿できるようになります。取り扱いには十分注意してください。

## ライセンス

MIT License

## 貢献

プルリクエストや Issue の報告を歓迎します。
