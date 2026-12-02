"""投稿ゲーム（games/ ディレクトリ）の読み込み機能のテスト。"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import gameapp

GAME_HTML = """<!-- minigame-meta
title: テスト風船
category: アクション
icon: 🎈
description: テスト用の投稿ゲームです。
-->
<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><title>テスト風船</title></head>
<body><h1>テスト風船</h1></body></html>
"""


class CommunityMetaTests(unittest.TestCase):
    def test_parse_valid_meta(self):
        meta = gameapp._parse_community_meta(GAME_HTML)
        self.assertEqual(meta["title"], "テスト風船")
        self.assertEqual(meta["category"], "アクション")
        self.assertEqual(meta["icon"], "🎈")

    def test_parse_missing_meta(self):
        self.assertIsNone(gameapp._parse_community_meta("<html></html>"))


class CommunityLoadTests(unittest.TestCase):
    def test_load_and_serve(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "unittest-balloon.html").write_text(GAME_HTML, encoding="utf-8")
            (d / "_draft.html").write_text(GAME_HTML, encoding="utf-8")
            bad = GAME_HTML.replace("アクション", "存在しないカテゴリ")
            (d / "unittest-badcat.html").write_text(bad, encoding="utf-8")
            with mock.patch.object(gameapp, "COMMUNITY_GAMES_DIR", d):
                games = gameapp._load_community_games()
            slugs = [g["slug"] for g in games]
            self.assertEqual(slugs, ["unittest-balloon"])
            client = gameapp.app.test_client()
            resp = client.get("/games/unittest-balloon")
            self.assertEqual(resp.status_code, 200)
            self.assertIn("テスト風船", resp.get_data(as_text=True))

    def test_builtin_slug_not_shadowed(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "omikuji.html").write_text(GAME_HTML, encoding="utf-8")
            with mock.patch.object(gameapp, "COMMUNITY_GAMES_DIR", d):
                games = gameapp._load_community_games()
            self.assertEqual(games, [])


if __name__ == "__main__":
    unittest.main()
