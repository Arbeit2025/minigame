#!/usr/bin/env python3
"""投稿ゲーム（games/*.html）の自動チェック。

使い方:
  python tools/check_submission.py games/<slug>.html [--boot]

チェック内容（docs/game-spec.md に対応）:
  1. slug の形式と、既存ゲーム（組み込み・投稿）との重複
  2. ファイルサイズ上限（200KB）
  3. minigame-meta の有無と title / description / category の妥当性
  4. 外部読み込み・外部通信・eval 等の禁止パターン
  5. --boot 指定時: 実際にアプリへ組み込んでページ表示できるか

終了コード: 0=全て合格, 1=不合格あり, 2=使い方エラー
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_BYTES = 200_000
SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
CATEGORIES = {
    "アクション", "脳トレ", "クイズ・知識", "創作",
    "対戦", "抽選・占い", "カード・数字", "脱出・謎解き",
}
META_RE = re.compile(r"<!--\s*minigame-meta\s*(.*?)-->", re.S)
BANNED = [
    (re.compile(r"""(?:src|href|action)\s*=\s*["']https?://""", re.I),
     "外部URLの読み込み/送信先（src/href/action）"),
    (re.compile(r"""url\(\s*['"]?https?://""", re.I),
     "CSS からの外部URL読み込み"),
    (re.compile(r"<\s*iframe", re.I), "iframe の埋め込み"),
    (re.compile(r"\bfetch\s*\("), "fetch による外部通信"),
    (re.compile(r"XMLHttpRequest"), "XMLHttpRequest による外部通信"),
    (re.compile(r"WebSocket"), "WebSocket による外部通信"),
    (re.compile(r"EventSource"), "EventSource による外部通信"),
    (re.compile(r"sendBeacon"), "sendBeacon による外部通信"),
    (re.compile(r"importScripts"), "importScripts による外部読み込み"),
    (re.compile(r"\beval\s*\("), "eval の使用"),
]


def builtin_slugs() -> set:
    src = (ROOT / "gameapp.py").read_text(encoding="utf-8")
    return set(re.findall(r'\{\s*\n\s*"slug": "([^"]+)"', src))


def parse_meta(text: str) -> dict | None:
    m = META_RE.search(text)
    if not m:
        return None
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            meta[key.strip()] = value.strip()
    return meta


def check_file(path: Path) -> list[str]:
    problems: list[str] = []
    slug = path.stem
    if path.parent.name != "games":
        problems.append(f"置き場所が games/ ではありません: {path}")
    if not SLUG_RE.match(slug) or slug.startswith("_"):
        problems.append(f"slug の形式が不正です: {slug}（半角小文字英数字とハイフンのみ）")
    if slug in builtin_slugs():
        problems.append(f"slug が組み込みゲームと重複しています: {slug}")
    others = {p.stem for p in (ROOT / "games").glob("*.html")} - {slug}
    if slug in others:
        problems.append(f"slug が他の投稿ゲームと重複しています: {slug}")
    data = path.read_bytes()
    if len(data) > MAX_BYTES:
        problems.append(f"ファイルサイズが上限超過です: {len(data)} bytes > {MAX_BYTES}")
    text = data.decode("utf-8", errors="replace")
    meta = parse_meta(text)
    if meta is None:
        problems.append("minigame-meta コメントがありません")
    else:
        if not meta.get("title"):
            problems.append("meta に title がありません")
        if not meta.get("description"):
            problems.append("meta に description がありません")
        if meta.get("category") not in CATEGORIES:
            problems.append(f"meta の category が不正です: {meta.get('category')!r}")
    for pattern, label in BANNED:
        if pattern.search(text):
            problems.append(f"禁止パターンを検出: {label}")
    if "<meta name=\"viewport\"" not in text and "<meta name='viewport'" not in text:
        problems.append("viewport の meta タグがありません")
    return problems


def boot_check(path: Path) -> list[str]:
    sys.path.insert(0, str(ROOT))
    import gameapp  # noqa: E402

    slug = path.stem
    client = gameapp.app.test_client()
    problems = []
    resp = client.get(f"/games/{slug}")
    if resp.status_code != 200:
        problems.append(f"ゲームページが表示できません: /games/{slug} -> {resp.status_code}")
    resp = client.get("/")
    if resp.status_code != 200:
        problems.append(f"トップページが表示できません: / -> {resp.status_code}")
    return problems


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print("usage: check_submission.py games/<slug>.html [--boot]")
        return 2
    path = Path(args[0])
    if not path.is_absolute():
        path = ROOT / path
    if not path.exists():
        print(f"FAIL: ファイルがありません: {path}")
        return 1
    problems = check_file(path)
    if "--boot" in argv and not problems:
        problems += boot_check(path)
    if problems:
        for p in problems:
            print(f"FAIL: {p}")
        return 1
    print(f"OK: {path.name} は全ての自動チェックを通過しました")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
