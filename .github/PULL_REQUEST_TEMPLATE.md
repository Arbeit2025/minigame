## 概要

（この PR の内容を1〜2行で）

## ゲーム投稿の場合のチェックリスト

- [ ] 追加したのは `games/<slug>.html` の新規ファイル1件だけ
- [ ] slug は半角小文字英数字とハイフンで、既存ゲームと重複していない
- [ ] 冒頭に `minigame-meta`（title / category / icon / description）を入れた
- [ ] 外部ファイルの読み込み・外部通信がない（単一ファイルで完結）
- [ ] 横スクロールが出ず、スマホでも遊べる
- [ ] 自分のオリジナル作品で、投稿ゲームはサイトの作品として公開されることに同意する

仕様: [docs/game-spec.md](docs/game-spec.md) ／ 雛形: [games/_template.html](games/_template.html)

自動チェック（Actions）の結果が PR にコメントされます。合格すると内容確認後に自動マージされます。
