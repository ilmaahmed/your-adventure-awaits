# story.py
# All scene data, story logic, and game-state functions
# Written for Group 1 (Ilma, Jeremy, Long) - CIS 3260

# ==========================================
# SCENE DATA
# ==========================================

scenes = {

    # ── ACT 1: The Cave Entrance ──────────────────────────────────────────
    "start": {
        "text": (
            "You wake up on cold stone, your head throbbing. A dim light flickers\n"
            "at the far end of the cave. The air smells of earth and something older.\n"
            "Two paths split before you: a narrow left tunnel humming with a strange\n"
            "vibration, and a wide right passage with claw marks scored into the walls."
        ),
        "options": ["Take the narrow left tunnel", "Take the wide right passage"],
        "next_scenes": ["left_tunnel", "right_passage"],
        "damage": 0,
        "item": None
    },

    # ── LEFT BRANCH ────────────────────────────────────────────────────────
    "left_tunnel": {
        "text": (
            "The hum grows louder as you creep forward. A glowing blue crystal juts\n"
            "from the wall — beautiful, but your hand cramps painfully when you reach\n"
            "for it. You pocket a shard anyway. Ahead, the tunnel opens into a\n"
            "underground river crossing. A rickety rope bridge sways over the rushing\n"
            "water. To the left of the bridge you spot a small wooden chest."
        ),
        "options": [
            "Cross the rope bridge",
            "Investigate the wooden chest first",
            "Look for another way across"
        ],
        "next_scenes": ["bridge_cross", "chest_room", "cave_shelf"],
        "damage": 5,
        "item": "Crystal Shard"
    },

    "chest_room": {
        "text": (
            "You pry open the chest. Inside: a coil of sturdy rope, a half-eaten\n"
            "biscuit, and a folded map of the cave system. The map shows a secret\n"
            "passage behind the waterfall on the river's east bank. Very useful."
        ),
        "options": [
            "Cross the rope bridge now",
            "Head to the waterfall passage shown on the map"
        ],
        "next_scenes": ["bridge_cross", "waterfall_passage"],
        "damage": 0,
        "item": "Cave Map"
    },

    "cave_shelf": {
        "text": (
            "You find a narrow ledge hugging the cave wall above the waterline.\n"
            "Halfway across, a loose rock crumbles under your foot. You scramble\n"
            "and catch yourself, but your ankle twists painfully. You make it across,\n"
            "but you're limping now."
        ),
        "options": ["Press on to the underground chamber", "Rest and bandage your ankle"],
        "next_scenes": ["underground_chamber", "rest_ledge"],
        "damage": 20,
        "item": None
    },

    "rest_ledge": {
        "text": (
            "You tear a strip from your sleeve and wrap your ankle tightly.\n"
            "The short rest does you good — the sharp pain fades to a dull ache.\n"
            "You feel steadier. Time to keep moving."
        ),
        "options": ["Head to the underground chamber"],
        "next_scenes": ["underground_chamber"],
        "damage": -15,   # negative damage = healing
        "item": None
    },

    "bridge_cross": {
        "text": (
            "The bridge groans with every step. Halfway across, three planks\n"
            "snap at once. You grab the rope railing and swing, crashing into\n"
            "the far bank. Bruised but alive, you haul yourself up and spot a\n"
            "torch bracket on the wall — with a torch still in it!"
        ),
        "options": ["Take the torch and head deeper", "Leave the torch and move quickly"],
        "next_scenes": ["take_torch", "underground_chamber_dark"],
        "damage": 15,
        "item": None
    },

    "take_torch": {
        "text": (
            "You yank the torch from its bracket. The flame steadies and pushes\n"
            "back the dark. With light in hand, you head deeper into the cave."
        ),
        "options": ["Continue to the underground chamber"],
        "next_scenes": ["underground_chamber"],
        "damage": 0,
        "item": "Torch"
    },

    "waterfall_passage": {
        "text": (
            "Behind the curtain of water lies a hidden corridor, dry and carved\n"
            "with ancient symbols. An old leather satchel hangs from a peg.\n"
            "Inside you find a Torch and a rusted key on a red ribbon.\n"
            "The passage leads straight to the underground chamber — safely."
        ),
        "options": ["Enter the underground chamber"],
        "next_scenes": ["underground_chamber"],
        "damage": 0,
        "item": ["Torch", "Rusted Key"]   # a list gives several items
    },

    # ── RIGHT BRANCH ───────────────────────────────────────────────────────
    "right_passage": {
        "text": (
            "The claw marks deepen as you walk. Around a bend you find the source:\n"
            "a sleeping cave bear, its enormous flank rising and falling slowly.\n"
            "Beyond it, you can see two exits — one low crawl tunnel and one tall\n"
            "archway carved with the same symbols you've seen elsewhere."
        ),
        "options": [
            "Sneak past the bear through the crawl tunnel",
            "Sneak past the bear through the carved archway",
            "Throw a rock to distract the bear, then run"
        ],
        "next_scenes": ["crawl_tunnel", "carved_archway", "bear_distract"],
        "damage": 0,
        "item": None
    },

    "bear_distract": {
        "text": (
            "You hurl a fist-sized rock toward the far wall. CRACK. The bear jolts\n"
            "awake and spins toward the noise — you sprint for the crawl tunnel.\n"
            "A massive paw swipes your back as you dive through. That is going to\n"
            "bruise badly, but you're through."
        ),
        "options": ["Crawl forward to the underground chamber"],
        "next_scenes": ["underground_chamber"],
        "damage": 25,
        "item": None
    },

    "crawl_tunnel": {
        "text": (
            "You drop to your hands and knees and inch through the low passage.\n"
            "The bear snorts but doesn't wake. At the end of the crawl you stand\n"
            "in a small alcove. A leather pouch on the ground holds a Torch and\n"
            "a handful of dried berries. You eat a few — surprisingly restorative."
        ),
        "options": ["Continue to the underground chamber"],
        "next_scenes": ["underground_chamber"],
        "damage": -10,
        "item": "Torch"
    },

    "carved_archway": {
        "text": (
            "The symbols above the archway glow faintly as you pass through.\n"
            "The bear stirs and growls but does not chase — as though the arch\n"
            "marks a boundary it won't cross. Beyond it, a short hall leads\n"
            "to the underground chamber. You also find a worn journal left by\n"
            "a previous explorer warning: 'The guardian only sleeps — carry light.'"
        ),
        "options": ["Proceed to the underground chamber"],
        "next_scenes": ["underground_chamber"],
        "damage": 0,
        "item": "Explorer's Journal"
    },

    # ── ACT 2: The Underground Chamber ────────────────────────────────────
    "underground_chamber": {
        "text": (
            "You emerge into a vast underground chamber. Phosphorescent moss\n"
            "casts everything in pale green. Three tunnels lead out:\n"
            "  [1] A tunnel marked with a flame symbol — warm air drifts from it.\n"
            "  [2] A tunnel sealed with a rusted iron gate, padlock intact.\n"
            "  [3] A tunnel from which you can hear distant, rhythmic drumming.\n"
            "You also notice a narrow crack in the wall, glowing a soft blue."
        ),
        "options": [
            "Enter the flame tunnel",
            "Try the locked gate tunnel",
            "Follow the drumming",
            "Squeeze through the glowing crack"
        ],
        "next_scenes": ["flame_tunnel", "locked_gate", "drumming_tunnel", "crystal_grotto"],
        "damage": 0,
        "item": None
    },

    "underground_chamber_dark": {
        "text": (
            "You arrive at the underground chamber without a light source.\n"
            "The phosphorescent moss barely reaches your eyes. You can make out\n"
            "three tunnel openings but can't see the markings clearly.\n"
            "You'll have to guess — or feel your way."
        ),
        "options": [
            "Feel along the left wall into the warm tunnel",
            "Try to break the gate you can faintly hear rattling",
            "Follow the distant drumming by sound alone",
            "Head toward a faint blue glow"
        ],
        "next_scenes": ["flame_tunnel", "locked_gate", "drumming_tunnel", "crystal_grotto"],
        "damage": 5,
        "item": None
    },

    # ── FLAME TUNNEL BRANCH ───────────────────────────────────────────────
    "flame_tunnel": {
        "text": (
            "The warm air becomes a blast of heat. You step into a chamber where\n"
            "a river of lava flows along a channel cut by ancient hands. A stone\n"
            "bridge crosses it, but the middle section has crumbled. The gap is\n"
            "about two meters — jumpable, but the ledge on the other side is narrow."
        ),
        "options": [
            "Jump the gap (risky)",
            "Look for something to bridge the gap"
        ],
        "next_scenes": ["lava_jump_success", "lava_bridge_build"],
        "damage": 0,
        "item": None
    },

    "lava_jump_success": {
        "text": (
            "You back up, sprint, and leap. Your lead foot lands perfectly.\n"
            "Your trailing foot clips the edge — your heart stops — but you\n"
            "throw your weight forward and roll onto solid ground. The heat\n"
            "singes your eyebrows. Beyond the bridge: the treasure vault door."
        ),
        "options": ["Approach the treasure vault door"],
        "next_scenes": ["vault_door"],
        "damage": 10,
        "item": None
    },

    "lava_bridge_build": {
        "text": (
            "You scan the chamber. Several long stalactites have fallen near\n"
            "the entrance. You drag three of them into position across the gap —\n"
            "not elegant, but stable. You cross carefully and find yourself\n"
            "standing before the treasure vault door."
        ),
        "options": ["Approach the treasure vault door"],
        "next_scenes": ["vault_door"],
        "damage": 0,
        "item": None
    },

    # ── LOCKED GATE BRANCH ────────────────────────────────────────────────
    "locked_gate": {
        "text": (
            "You rattle the padlock. Heavy iron — needs a key. You search your\n"
            "pockets. Do you have a Rusted Key? If not, you'll need to find\n"
            "another way through, or force it."
        ),
        "options": [
            "Use the Rusted Key (if you have it)",
            "Force the gate open with brute strength",
            "Go back and try a different tunnel"
        ],
        "next_scenes": ["key_gate_open", "force_gate", "underground_chamber"],
        "damage": 0,
        "item": None
    },

    "key_gate_open": {
        "text": (
            "The key turns with a satisfying clunk. Beyond the gate is a smooth-\n"
            "hewn corridor lit by oil lamps that somehow still burn. At the end\n"
            "stands the treasure vault door — and you arrive without a scratch."
        ),
        "options": ["Approach the treasure vault door"],
        "next_scenes": ["vault_door"],
        "damage": 0,
        "item": None
    },

    "force_gate": {
        "text": (
            "You wrap your hands around the bars and heave. The lock holds but\n"
            "the old hinges give way with a screech of metal. You tumble through,\n"
            "cutting your palms on a jagged edge. Painful, but effective.\n"
            "The corridor beyond leads directly to the vault door."
        ),
        "options": ["Approach the treasure vault door"],
        "next_scenes": ["vault_door"],
        "damage": 20,
        "item": None
    },

    # ── DRUMMING TUNNEL BRANCH ────────────────────────────────────────────
    "drumming_tunnel": {
        "text": (
            "The drumming grows until you can feel it in your chest. You step\n"
            "into a circular cave where a tribe of small, grey-skinned creatures\n"
            "sit around a fire, drumming on hollow bones. They freeze when they\n"
            "see you. Their elder steps forward and speaks in a language you don't\n"
            "know — but the gesture is clear: trade or leave."
        ),
        "options": [
            "Offer your Crystal Shard as a gift",
            "Offer your Explorer's Journal",
            "Back away slowly and retreat"
        ],
        "next_scenes": ["tribe_gift_crystal", "tribe_gift_journal", "underground_chamber"],
        "damage": 0,
        "item": None
    },

    "tribe_gift_crystal": {
        "text": (
            "The elder's eyes go wide at the Crystal Shard. She takes it reverently,\n"
            "holds it to the firelight, and then gestures for you to follow.\n"
            "They lead you through a back passage — clean, well-lit, and short —\n"
            "directly to the vault door. The elder presses a Torch into your hands\n"
            "as a parting gift."
        ),
        "options": ["Approach the treasure vault door"],
        "next_scenes": ["vault_door"],
        "damage": 0,
        "item": "Torch"
    },

    "tribe_gift_journal": {
        "text": (
            "The elder pages through the Explorer's Journal and laughs — it seems\n"
            "the explorer wrote some unflattering things about cave creatures.\n"
            "The tribe doesn't attack, but they chase you back out of the tunnel,\n"
            "pelting you with small pebbles. You retreat, bruised and embarrassed."
        ),
        "options": ["Try a different tunnel in the underground chamber"],
        "next_scenes": ["underground_chamber"],
        "damage": 15,
        "item": None
    },

    # ── CRYSTAL GROTTO BRANCH (expansion) ────────────────────────────────
    "crystal_grotto": {
        "text": (
            "You squeeze through the crack into a grotto lined with blue crystals,\n"
            "the same kind as the shard from the left tunnel. A still pool glows\n"
            "in the center. Beside it, a stone statue of a robed figure holds out\n"
            "a pedestal, and on the pedestal rests a silver amulet."
        ),
        "options": [
            "Drink from the glowing pool",
            "Lift the amulet from the pedestal",
            "Go back to the underground chamber"
        ],
        "next_scenes": ["pool_drink", "guardian_awakens", "underground_chamber"],
        "damage": 0,
        "item": None
    },

    "pool_drink": {
        "text": (
            "The water is cold and tastes faintly of metal. Warmth spreads\n"
            "through your chest, and your aches and bruises fade."
        ),
        "options": [
            "Lift the amulet from the pedestal",
            "Go back to the underground chamber"
        ],
        "next_scenes": ["guardian_awakens", "underground_chamber"],
        "damage": -25,
        "item": None
    },

    "guardian_awakens": {
        "text": (
            "The moment the amulet leaves the pedestal, the statue's eyes flare\n"
            "blue. Stone grinds against stone as the guardian steps down and\n"
            "turns its blank face toward you. The explorer's warning was right:\n"
            "the guardian only sleeps."
        ),
        "options": [
            "Raise your torch toward the guardian",
            "Drop the amulet and run"
        ],
        "next_scenes": ["guardian_torch", "guardian_flee"],
        "damage": 0,
        "item": None
    },

    "guardian_torch": {
        "text": (
            "The torchlight washes over the guardian. It stops, then slowly\n"
            "bows its head and closes your fingers around the amulet. Carved\n"
            "on the back you read: 'For the one who opens the true door.'"
        ),
        "options": ["Return to the underground chamber"],
        "next_scenes": ["underground_chamber"],
        "damage": 0,
        "item": "Ancient Amulet"
    },

    "guardian_flee": {
        "text": (
            "You drop the amulet and bolt. A stone fist clips your shoulder as\n"
            "you dive back through the crack. Behind you, the guardian returns\n"
            "to its pedestal and goes still again."
        ),
        "options": ["Catch your breath in the underground chamber"],
        "next_scenes": ["underground_chamber"],
        "damage": 25,
        "item": None
    },

    # ── ACT 3: The Vault Door ─────────────────────────────────────────────
    "vault_door": {
        "text": (
            "The vault door is massive — iron-banded stone etched with a riddle\n"
            "in old script. Below the riddle are three levers:\n\n"
            "  The riddle reads: 'I have cities, but no houses live in me.\n"
            "   I have mountains, but no trees grow on me.\n"
            "   I have water, but no fish swim in me. What am I?'\n\n"
            "  Lever 1 is labeled: COMPASS\n"
            "  Lever 2 is labeled: MAP\n"
            "  Lever 3 is labeled: CLOCK\n\n"
            "  Beside the levers is a small round hollow in the stone."
        ),
        "options": [
            "Pull Lever 1 — COMPASS",
            "Pull Lever 2 — MAP",
            "Pull Lever 3 — CLOCK",
            "Press something into the round hollow"
        ],
        "next_scenes": ["vault_wrong", "vault_open", "vault_wrong", "secret_ending"],
        "damage": 0,
        "item": None
    },

    "vault_wrong": {
        "text": (
            "The lever clicks — and the floor trembles. A panel in the ceiling\n"
            "slides open and a torrent of icy water floods in. You have seconds.\n"
            "You sprint back to the corridor. The water chases you — you dive\n"
            "through the doorway as it slams shut. You're soaked, freezing, and\n"
            "have to try the vault door again."
        ),
        "options": ["Return to the vault door and try again"],
        "next_scenes": ["vault_door"],
        "damage": 20,
        "item": None
    },

    "vault_open": {
        "text": (
            "The door shudders, grinds, and slowly swings inward. Warm golden\n"
            "light spills out. Beyond it lies a chamber piled with ancient\n"
            "coins, gemstones, carved ivory, and at the very center — a glowing\n"
            "crystal orb that pulses gently, as if breathing.\n\n"
            "You've done it."
        ),
        "options": [],
        "next_scenes": [],
        "damage": 0,
        "item": "Treasure"
    },

    "secret_ending": {
        "text": (
            "You press the Ancient Amulet into the hollow. It fits perfectly.\n"
            "The levers sink into the wall, and instead of the vault door, the\n"
            "floor itself opens onto a spiral stair lit with blue crystal.\n"
            "At the bottom waits the real treasure room, untouched for centuries,\n"
            "and a tunnel leading up to daylight. The guardian's words make sense\n"
            "now: this was the true door."
        ),
        "options": [],
        "next_scenes": [],
        "damage": 0,
        "item": "Guardian's Treasure"
    },

    # ── GAME OVER ─────────────────────────────────────────────────────────
    "lose": {
        "text": "The cave claims another soul. Darkness closes in...",
        "options": [],
        "next_scenes": [],
        "damage": 0,
        "item": None
    }
}


# ==========================================
# STORY FUNCTIONS
# ==========================================

def Retrieve_intro(player_name):
    """Returns the introductory story text, personalised to the player."""
    return (
        f"Welcome, {player_name}, to 'Your Adventure Awaits'!\n"
        "Survive the dangerous cave, manage your health, collect items,\n"
        "and uncover the hidden treasure. Your choices shape your fate."
    )


def Retrieve_scene(scene):
    """Returns the dictionary data for the requested scene, or None if not found."""
    return scenes.get(scene, None)


ENDINGS = ("vault_open", "secret_ending", "lose")


def Is_ending(scene):
    """Returns True if the scene is a win or lose ending."""
    return scene in ENDINGS


def Retrieve_ending_message(scene):
    """Returns the final message depending on how the player finished."""
    if scene == "vault_open":
        return (
            "Congratulations! You solved the riddle, claimed the treasure,\n"
            "and escaped the cave a legend. Well played!"
        )
    elif scene == "secret_ending":
        return (
            "SECRET ENDING! You found the guardian's amulet and opened the true\n"
            "door. Very few adventurers ever see this room. Legendary!"
        )
    elif scene == "lose":
        return "Game Over. The cave wins this time. Better luck next run!"
    return ""


def Inventory_update(inventory, item):
    """Adds an item (or a list of items) to the inventory, skipping duplicates."""
    if item is None:
        return inventory
    items = item if isinstance(item, list) else [item]
    for it in items:
        if it not in inventory:
            inventory.append(it)
    return inventory


def Apply_damage(health, damage):
    """
    Applies damage (or healing if damage is negative) and clamps health to [0, 100].
    Returns the new health value.
    """
    health -= damage          # subtracting a negative value heals
    health = max(0, min(100, health))
    return health


# (scene, choice_index) -> (required item, message if missing, used up?)
ITEM_REQUIREMENTS = {
    ("locked_gate", 0): (
        "Rusted Key",
        "\n[!] You search your pockets — you don't have a Rusted Key!",
        False,
    ),
    ("guardian_awakens", 0): (
        "Torch",
        "\n[!] You have no torch! You'll have to run.",
        False,
    ),
    ("vault_door", 3): (
        "Ancient Amulet",
        "\n[!] You have nothing that fits the hollow.",
        False,
    ),
    ("drumming_tunnel", 0): (
        "Crystal Shard",
        "\n[!] You don't have a Crystal Shard to offer.",
        True,
    ),
    ("drumming_tunnel", 1): (
        "Explorer's Journal",
        "\n[!] You don't have an Explorer's Journal to offer.",
        True,
    ),
}


def Check_item_requirement(scene, choice_index, inventory):
    """
    Handles choices that need a specific item.
    Returns (allowed, message). If the item is used up (e.g. a gift),
    it is removed from the inventory.
    """
    requirement = ITEM_REQUIREMENTS.get((scene, choice_index))
    if requirement is None:
        return True, ""
    item, message, consumed = requirement
    if item not in inventory:
        return False, message
    if consumed:
        inventory.remove(item)
    return True, ""


def Enter_scene(scene_name, health, inventory):
    """
    Moves the player into a scene: applies damage/healing, redirects to the
    lose scene if health runs out, and picks up any items.
    Returns (scene_name, scene_data, health, inventory).
    scene_data is None if the scene doesn't exist.
    """
    scene_data = Retrieve_scene(scene_name)
    if scene_data is None:
        return scene_name, None, health, inventory

    health = Apply_damage(health, scene_data["damage"])
    if health <= 0:
        scene_name = "lose"
        scene_data = Retrieve_scene("lose")

    inventory = Inventory_update(inventory, scene_data["item"])
    return scene_name, scene_data, health, inventory


# ==========================================
# SCORING
# ==========================================

ENDING_POINTS = {"vault_open": 100, "secret_ending": 250, "lose": 0}
POINTS_PER_ITEM = 10


def Calculate_score(ending_scene, health, inventory):
    """Score = points for the ending + health left + 10 per item collected."""
    return ENDING_POINTS.get(ending_scene, 0) + health + POINTS_PER_ITEM * len(inventory)
