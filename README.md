# gemillion-the-game
Yet another game, this one is from Gokturk

**Gemillion** is a daily Steam-games trivia game, inspired by Krillion. Each day you get 7 categories ("Name a horror game") and 25 seconds for each. Name a game that fits: the less known it is, the deeper you dig. Rare finds are worth more: Ordinary Rock 10 · Ordinary Gem 30 · Rare Gem 60 · Hidden Gem 85 · One In A Gemillion 100.

- 13 languages
- About 117,000 Steam games and 500 prompts. Tags come from Steam, plus hand-made corrections (Steam does not tag Fallout as dystopian, for example)
- Every prompt has 12 Ordinary Rocks, about 20 Ordinary Gems, about 40 Rare Gems and 2 hand-set One In A Gemillion games; every other valid answer is a Hidden Gem
- Autocorrect for typos, protection against guessing random words

## Run it
It's a static site: `index.html` loads `games.json`. Serve the folder with any web server, for example:

```
python3 -m http.server 8000
```

then open http://localhost:8000. (Opening index.html straight from disk won't load games.json in most browsers.)

## Files
- `index.html`: the whole game (HTML, CSS and JavaScript)
- `games.json`: game list, categories and rarity scores
- `tools/`: the scripts that built `games.json` (`v9/` is the current set: `crawl4.py` reads the Steam store, `write.py` builds the file)

Not affiliated with Steam or Valve.
