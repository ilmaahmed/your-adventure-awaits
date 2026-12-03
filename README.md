# Your Adventure Awaits

A choose-your-path cave adventure game in Python. You wake up in a cave and have to make choices, manage your health, collect items and find the hidden treasure. There's also a secret ending for players who explore.

![Gameplay screenshot](screenshots/gameplay.png)

## Features

- Branching story with three endings (win, secret ending, game over)
- Health system with damage and healing
- Inventory, with items that unlock or block certain choices
- Score at the end of each game, with a high score saved between runs
- Two ways to play: a window with clickable buttons, or the terminal
- Unit tests for the game rules

## How to play

Requires Python 3. No extra packages are needed to play.

**Window version:**
```
python gui.py
```

**Terminal version:**
```
python game.py
```

Your score is 100 points for winning (250 for the secret ending), plus your remaining health, plus 10 points per item collected.

## Running the tests

```
pip install pytest
python -m pytest
```

## Files

| File | What it does |
|------|--------------|
| `gui.py` | Window version (Tkinter) |
| `game.py` | Starts the terminal version |
| `main.py` | Terminal display, input and game loop |
| `story.py` | All scenes, items, rules and scoring |
| `scores.py` | Saves and loads the high score |
| `tests/` | Unit tests |

Both versions use the same `story.py`, so story changes show up in both.

## Adding to the story

Each scene is an entry in the `scenes` dictionary in `story.py`:

```python
"scene_name": {
    "text": "What the player sees.",
    "options": ["Choice 1", "Choice 2"],
    "next_scenes": ["scene_for_choice_1", "scene_for_choice_2"],
    "damage": 10,          # negative number heals
    "item": "Torch"        # None, one item, or a list of items
},
```

To make a choice require an item, add it to `ITEM_REQUIREMENTS` in `story.py`. The tests check that every scene links up correctly, so run them after adding scenes.

## History

Started as a group project for CIS 3260 at Georgia State University (Ilma, Jeremy, Long). Extended afterwards with:

- Bug fixes (the Rusted Key, the bridge torch, item checks, repeated damage)
- A new area: the crystal grotto, the guardian and the Ancient Amulet
- A secret ending
- Scoring and a saved high score
- The window version
- Unit tests
