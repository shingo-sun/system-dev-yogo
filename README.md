# 世界一わかりやすい システム開発の用語

スマホで読む用語集アプリ（1ファイルのHTML）。

- 公開URL: https://system-dev-yogo.vercel.app
- 収録語数: 862語（A–Z → 五十音順）

## 公開の仕組み

GitHubの `main` にプッシュすると、Vercel（プロジェクト system-dev-yogo、Root Directory = `site`）が自動でデプロイする。

## フォルダ

| 場所 | 中身 |
|---|---|
| `site/` | 公開用の1ファイルHTML（Vercelにデプロイ） |
| `目次_v2.md` | 目次と編集ルール・追加履歴 |
| `src/terms.json` | 用語の一覧（語・英語・分野・追加日） |
| `src/body/` | 本文（`語|読み|ひとことで|くわしく|関連語|注`）、使う場面（今は表示しない）、`en/` に本文の英訳（`語|English`） |
| `src/build/` | アプリのHTMLを作るスクリプト（図・読み上げ・記録） |

## 作り直し

```
cd src
python3 sort_terms.py          # 読みを付けて並べる → sorted.json
python3 make_v2.py             # 目次_v2.md
python3 body/check_body.py     # 参照・100文字・使う場面のチェック
cd build && python3 build_book.py ../sorted.json ../body ../../site/index.html   # スマホ用のHTMLだけを作る
```

## ルール

- 説明文（ひとことで＋くわしく）は100文字以内
- 全語に簡易図と本文の英訳（英訳は英語の声で読み上げる）
- 追加した語は7日間 NEW 表示
- 書籍（紙面・PDF）の形式は持たない（2026-12-08 に廃止）
