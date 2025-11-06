# scraping-chatgpt

PythonでChatGPTに質問を送信し、回答を取得するWebスクレイピングツールです。

## 概要

このプロジェクトはSeleniumを使用してChatGPTのWebインターフェースを自動操作し、コマンドラインから質問を送信して回答を取得します。日本語の質問に対応しており、ChatGPTの日本語版サイトを使用します。

## 機能

- コマンドラインからの質問入力
- ChatGPT Webサイトの自動操作
- 回答のテキスト抽出と表示

## インストール

### 前提条件

- Python 3.13以上
- uv（最新のPythonパッケージマネージャー）
- Chromiumブラウザ
- ChromeDriver

### 依存関係のインストール

uvを使用して依存関係をインストール：

```bash
uv sync
```

または、手動でseleniumをインストール：

```bash
uv add selenium
```

### ブラウザとドライバの設定

1. Chromiumブラウザをインストール
2. ChromeDriverをインストールし、`/usr/bin/chromedriver` に配置
3. Chromiumのバイナリパスが `/usr/bin/chromium-browser` であることを確認

## 使い方

```bash
python main.py "質問内容"
```

### 例

```bash
python main.py "特定扶養親族とは？"
```

## 注意事項

- このツールはChatGPTのWebインターフェースをスクレイピングするため、UIの変更により動作しなくなる可能性があります
- ChatGPTの利用規約を遵守してご使用ください
- 自動化されたアクセスに関する制限がある場合があります

## 技術仕様

- Python 3.13+
- uv（パッケージマネージャー）
- Selenium 4.38.0+
- Chromiumブラウザ
- ChromeDriver

## ライセンス

MITライセンス
