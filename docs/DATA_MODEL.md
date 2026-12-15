# データモデル

## entries/ — 根拠ニュース（1件1ファイル）

`entries/YYYY/MM/<id>.yaml`。形式は `schema/entry.schema.json`。
任意フィールド `products` に、影響する製品 id（例: `xcode`, `jetpack-compose`）を入れると、
`status/` と突き合わせやすくなる。

## status/ — 現在の状態（1製品1ファイル）

`status/<id>.yaml`。形式は `schema/status.schema.json`。

- `current`: 現在の要件・現行バージョン（未確認なら null）
- `latest_stable`: 最新安定版（未確認なら null）
- `deadlines`: 期限のリスト。各項目に `date` / `description_ja` / `evidence_url`
- `eol`: サポート終了日
- `deprecated`: 非推奨かどうか
- `evidence_urls`: 公式根拠ページ
- `last_verified_at`: 公式ページで最後に確認した日。未確認のテンプレートは null

**null のまま公開しないこと。** 値を入れる前に必ず `evidence_urls` の公式ページで確認し、
`last_verified_at` を入れる。推測で期限を書かない。

## 将来の MCP ツール案

- `check_stack`: 製品名とバージョンのリストを受け取り、緊急度順に返す
  - 今すぐ対応: 既知の脆弱性、ストア提出が止まる
  - 期限が近い: EOL・必須アップデートまで3か月以内
  - 計画的に対応: 新しい安定版、deprecated 予告
  - 問題なし: サポート期間内で関連脆弱性なし
- `upcoming_deadlines`: 期限が近い対応事項
- `search_updates`: タグ・期間・重要度・キーワードで根拠ニュースを検索
- `get_status`: 1製品の現在状態と根拠リンク

脆弱性は OSV (https://osv.dev/) などの公開 API を参照し、自前 DB は持たない。
言語・ランタイムの EOL は endoflife.date を補助に使いつつ、公式ポリシーへのリンクを併記する。
