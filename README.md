# 世界一わかりやすい システム開発の用語

アルファ・ナレッジ「世界一わかりやすい」シリーズ第3弾の原稿とビューア。

- 公開URL: https://system-dev-yogo.vercel.app
- 収録語数: 844語（A–Z → 五十音順）／A5紙面 324ページ

## 公開の仕組み

GitHubの `main` にプッシュすると、Vercel（プロジェクト system-dev-yogo、Root Directory = `site`）が自動でデプロイする。

## フォルダ

| 場所 | 中身 |
|---|---|
| `site/` | 公開用の1ファイルHTML（Vercelにデプロイ） |
| `システム開発の用語.pdf` | A5紙面のPDF |
| `目次_v2.md` | 目次と編集ルール・追加履歴 |
| `src/terms.json` | 用語の一覧（語・英語・分野・追加日） |
| `src/body/` | 本文（`語|読み|ひとことで|くわしく|関連語|注`）と使う場面 |
| `src/build/` | 組版・図・ビューアのスクリプト |

## 作り直し

```
cd src
python3 sort_terms.py          # 読みを付けて並べる → sorted.json
python3 make_v2.py             # 目次_v2.md
python3 body/check_body.py     # 参照・100文字・使う場面のチェック
cd build && python3 build_book.py ../sorted.json ../body ../../site/index.html
```

## ルール

- 説明文（ひとことで＋くわしく）は100文字以内
- 全語に簡易図と「使う場面」の一行
- 追加した語は7日間 NEW 表示
