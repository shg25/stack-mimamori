# Stack Mimamori

あなたのスタック、まだ大丈夫？ 期限・脆弱性・公式ニュースをまとめて見守る。

公式ニュースを根拠に、「今どういう状態か」「いつ期限か」「運用中のサービスはアップデートすべきか」を
確認できるようにする、構造化データのリポジトリです。将来は Cloudflare Workers 上の MCP サーバーから
検索できる形を目指します。記事本文や画像は転載せず、メタデータと自分の言葉による日本語要約だけを置きます。

## 3層のデータ

1. **現在の状態** (`status/`) — ストア要件、最新安定版、サポート中バージョン、deprecated 状態
2. **期限とライフサイクル** (`status/` の `deadlines` / `eol`) — 必須化期限、EOL、作成・更新ブロック日
3. **根拠ニュース** (`entries/`) — 公式発表へのリンク、日本語要約、なぜ重要か、最終確認日

脆弱性データベースは自前で抱えず、OSV などの公開 API を参照して組み合わせる想定です
（`docs/DATA_MODEL.md` 参照）。

## 対象（まずアプリ開発から）

- App Store Connect / Google Play のリリース要件
- iOS / Swift / Xcode、Android / Kotlin / Jetpack Compose
- Node.js / Python など言語・ランタイム
- AWS Lambda ランタイム、主要サービスの deprecated 情報
- Claude Code などの AI エージェント / MCP

データの形と運用が固まったら、他の言語・フレームワーク・クラウドへ広げます。

## 選定基準

- 公式情報を中心にし、SNS・コミュニティは盛り上がりの検知として補助的に使う
- 期限・破壊的変更・対応が必要なものを優先する
- マーケティング、リージョン拡大、細かいパッチは原則入れない
- 1日最大5件。価値のあるものがなければ無理に埋めない

## 使い方（開発）

```bash
pip install pyyaml jsonschema
python scripts/validate.py
python scripts/build_index.py   # index.json を生成（MCP サーバーが読む想定）
```

## 運用

1. 公式 RSS などから候補を集める（`candidates/`、未選定）
2. 選定したものだけ `entries/` に追加する（重複は URL で判定）
3. 状態が変わるニュースは、対応する `status/` も更新し `last_verified_at` を入れる
4. `validate.py` で検証し、`build_index.py` で `index.json` を生成する

## ライセンス

- コード: MIT（`LICENSE`、著作権者名は公開時に確定）
- データ（要約・メタデータ）: CC BY 4.0（`DATA_LICENSE.md`）
- リンク先の記事・ドキュメントの権利は各権利者に帰属します
