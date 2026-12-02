# minigame (Mini Game Collection)

[![CI](https://github.com/Arbeit2025/minigame/actions/workflows/ci.yml/badge.svg)](https://github.com/Arbeit2025/minigame/actions/workflows/ci.yml) [![Release](https://img.shields.io/github/v/release/Arbeit2025/minigame)](https://github.com/Arbeit2025/minigame/releases) [![License: MIT](https://img.shields.io/github/license/Arbeit2025/minigame)](LICENSE)

Language: [日本語](README.md) | English | [简体中文](README.zh.md) | [한국어](README.ko.md)

A mini game portal built with Flask + SQLite. The top page is a game index; pick a genre or a game card to play. Genre filters narrow the list to that genre. No registration, free to play.

![Demo](docs/demo.gif)

**Live site: https://minigame-b1qp.onrender.com/**

## Join us

This portal accepts game submissions from everyone.

- **Submit a game** — Send a pull request that adds a single HTML file under `games/`. See the spec in [docs/game-spec.md](docs/game-spec.md), the starter file [games/_template.html](games/_template.html), and the guide in [CONTRIBUTING.md](CONTRIBUTING.md). PRs that pass the automated checks (format, no external requests, and the page actually renders inside the site) are merged automatically after a content review.
- **Propose a game idea** — Use the "game idea" issue template. Ideas for games you would like to see are welcome too.
- Submitted games are published as works of this site (authorship is unified under the site name).

## Games

| Game | Genre | Description |
| --- | --- | --- |
| 🎲 Roulette Draw | Lottery & Fortune | Register candidates and draw; results are stored in the database. Weights (odds) supported |
| 🔮 Omikuji Fortune | Lottery & Fortune | Press the button for today's fortune, from great luck to great misfortune, with a short message |
| 🃏 High & Low | Cards & Numbers | Guess whether the next card is higher or lower. Consecutive correct guesses build your score |
| 🔢 Number Guessing | Cards & Numbers | Guess the secret number from 1 to 100 using hints. Fewer tries make a better record |
| ⚡ Reaction Test | Action | Click the moment the screen turns green; your reaction time is measured in milliseconds |
| ⏱️ Stopwatch Challenge | Action | Try to stop the timer at exactly 10.00 seconds; the smallest error wins |
| ✊ Rock Paper Scissors | Versus | Play against the CPU and extend your winning streak |
| 🎰 Emoji Slots | Lottery & Fortune | Coin-based slot machine. Three of a kind pays big, pairs pay too. Coins are saved |
| 🎯 Dice Duel | Versus | You and the CPU each roll two dice. Doubles earn a bonus; best total is recorded |
| 🪙 Coin Toss | Lottery & Fortune | Predict heads or tails and flip. Compete for the longest correct streak |
| ➗ Math Drill | Brain Training | Solve 10 arithmetic problems in a row; time to a perfect run is recorded |
| 🧠 Memory Test | Brain Training | Memorize and retype a digit string. Each success adds a digit |
| ⌨️ Typing | Action | Type 5 romanized words accurately; total time is recorded |
| 🎨 Stroop Test | Brain Training | Answer with the ink color, not the word. 10 questions scored by accuracy and speed |
| 🂡 Concentration | Brain Training | Flip 12 emoji cards to match 6 pairs. Fewest moves is the record |
| 🚪 Monty Hall | Brain Training | The classic 3-door probability puzzle, with switch/stay win-rate statistics |
| ❓ Quiz | Quiz & Knowledge | 10 four-choice questions drawn from a bank of 20+ general-knowledge questions |
| 🔍 Which Is More? | Brain Training | Pick the side with more emojis. Consecutive correct answers are recorded |
| 🔟 Number Sort | Action | Click the numbers 1 to 9 in order as fast as you can |
| 🌍 World Geography Quiz | Quiz & Knowledge | 10 three-choice questions about countries, capitals, and flags (about 45 countries) |
| 🚪 Escape Cocoa's Room | Escape & Puzzle | Search Cocoa's room and find the door key in this small escape game |
| 🧪 Escape the Science Lab | Escape & Puzzle | Use the blackboard hints and lab tools to escape |
| ☕ Escape the Café Storeroom | Escape & Puzzle | Search the café storeroom and find its key |
| 🕵️ Passcode Deduction | Brain Training | Deduce a 4-digit code with no repeated digits from hit-and-blow clues |
| 👟 Shoe Toss | Action | Stop the swinging power gauge at the right moment to launch a shoe; distance is the record |
| 🎣 Fishing Pond Guide | Action | React when the float sinks to catch fish. 12 species to collect; faster reactions meet rarer fish |
| 🏃 Dodge Survivor | Action | Dodge enemies closing in from all sides. They grow in number and speed over time |
| ⛄ Snowball Roll | Action | Steer a rolling snowball left and right to avoid rocks. Distance is the record |
| 🇨🇳 Chinese Word Gacha | Quiz & Knowledge | Draw a Chinese word from the gacha and collect all 110 words |
| 🇬🇧 English Word Gacha | Quiz & Knowledge | The English version: draw a word and collect all 110, with readings, translations, and examples |
| 🌟 Esperanto Word Gacha | Quiz & Knowledge | The Esperanto version: draw a word and collect all 110, with translations and examples |
| ☕ Three Girls Type Quiz | Lottery & Fortune | Answer 8 questions to find whether you are the Cocoa, Mocha, or Chai type |
| 🍮 Today's Snack Quiz | Lottery & Fortune | 6 questions about your mood and appetite recommend today's snack |
| 📚 Study Type Quiz | Lottery & Fortune | 8 questions about how you study reveal your study type, with a small tip |
| 👾 Pixel Art Board | Creative | A 16x16 canvas with a 12-color palette. Save your art as PNG; 16 prompts included |
| 🧩 Slide Puzzle | Brain Training | Slide the 3x3 number panels into order. Shuffled from the solved state, so it is always solvable |
| 👆 1-to-25 Touch | Action | Tap the numbers 1 to 25 scattered on a 5x5 grid in order, against the clock |
| ⭕ Tic-Tac-Toe | Versus | Play against the CPU; choose to move first or second |
| 🔤 Shiritori Battle | Versus | Word-chain battle against the CPU using a built-in list of 176 hiragana nouns |
| 🎈 Balloon Pop | Action | Pop balloons for 30 seconds. Normal balloons +1, bombs -3 |

## Adding games (for developers)

- Built-in games: add one entry to the `GAMES` list in `gameapp.py` plus its route and template, and it appears on the top page and genre lists automatically.
- Submitted games: place a single HTML file at `games/<slug>.html` and it is loaded at startup and listed automatically. Write the title, genre, and description in the `minigame-meta` comment at the top of the file (see [docs/game-spec.md](docs/game-spec.md)).

## Run locally

```bash
pip install -r requirements.txt
python gameapp.py
```

Then open http://127.0.0.1:5000. The session secret key can be changed with the `SECRET_KEY` environment variable (a local-use default applies when unset).

## Deploy (Render)

This repository includes a `render.yaml` for Render.

1. In Render, choose **New → Blueprint** and select this repository (for a manual Web Service: Build Command `pip install -r requirements.txt`, Start Command `gunicorn gameapp:app`, Health Check Path `/healthz`)
2. `SECRET_KEY` is generated automatically by render.yaml
3. The deployed URL becomes the live site

Note: on the free plan, SQLite data (roulette tables and draw results) may be lost on redeploys or restarts. The site itself notes this as well.

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT License (see [LICENSE](LICENSE))
