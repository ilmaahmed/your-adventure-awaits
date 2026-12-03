# Your Adventure Awaits

A short text adventure game played in the terminal. You wake up in a cave and have to make choices, manage your health, collect items and find the hidden treasure.

Started as a group project for CIS 3260 (Ilma, Jeremy, Long) and extended afterwards.

## How to play

Requires Python 3. No extra packages needed.

```
python game.py
```

Type the number of your choice and press Enter. If your health hits 0, the cave wins.

## Files

| File | What it does |
|------|--------------|
| `game.py` | Starts the game |
| `main.py` | Display, input and the main game loop |
| `story.py` | All scenes, items and game rules |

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

To make a choice require an item, add it to `ITEM_REQUIREMENTS` in `story.py`.
