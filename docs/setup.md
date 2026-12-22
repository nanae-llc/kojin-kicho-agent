# 設定の手順

## 1. 必要なものをそろえる
- Claude の有料プラン（Claude Code が使えるもの）と、Claude Code のインストール
- freee会計（個人事業主向けプラン）のアカウント
- 銀行口座・クレジットカードを freee に連携しておく（明細の自動取得のため）

## 2. このリポジトリを複製する
```
git clone https://github.com/nanae-llc/kojin-kicho-agent.git
cd kojin-kicho-agent
```

## 3. freee の MCP サーバーを設定する
freee 公式の MCP サーバー（`freee-mcp`）の手順に従って、Claude Code に追加します。
- 公式の手順：https://github.com/freee/freee-mcp
- **サーバーの名前は `freee` にしてください。** このリポジトリの `.claude/settings.json`（登録は毎回確認、削除は禁止）は、この名前を前提にしています。別の名前にした場合は、`settings.json` の `mcp__freee__` の部分をその名前に合わせて直してください。
- 設定できたら、Claude Code で `/mcp` と入力し、freee がつながっているか確かめます。

## 4. 初期設定をする
Claude Code をこのフォルダで開き、次のように話しかけます。
```
初期設定して
```
事業の基本情報（業種、青色／白色、インボイス登録の有無など）を聞かれるので答えてください。内容は `data/profile.md` に保存されます（公開されません）。

## 5. 毎月の記帳
```
今月の記帳を進めて
```
領収書や請求書の写真・PDF は、先に `inbox/` フォルダに入れておいてください。
