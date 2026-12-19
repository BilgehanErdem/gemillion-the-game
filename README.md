# gemillion-the-game
Yet another game, this one is from Gokturk

**Gemillion** is a daily Steam-games trivia game, inspired by Krillion. Each day you get 7 categories ("Name a horror game") and 25 seconds for each. Name a game that fits: the less known it is, the deeper you dive. Rare finds are worth more: Ordinary Rock 10 · Ordinary Gem 30 · Rare Gem 60 · Hidden Gem 85 · One In A Gemillion 100.

- Languages: Türkçe, English (Canada), English (US)
- About 51,800 Steam games, taken from Steam's own store tags and review counts (December 2026)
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
- `tools/`: the scripts that built `games.json` (`crawl.py` reads Steam's store tag search, `mk5.py` builds the file)

Not affiliated with Steam or Valve.
