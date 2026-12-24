"""Word list and helpers for the anagram game."""

import random

WORDS = """lion, tiger, apple, beach, bread, chair, cloud, dance, dream, earth, flame, ghost,
grape, heart, house, juice, knife, light, magic, night, ocean, plant, queen, river, smile, storm,
train, anchor, autumn, bridge, castle, cheese, circle, desert, dragon, engine, forest, garden,
guitar, island, jungle, knight, lemon, mirror, muscle, orange, pencil, pirate, planet, puzzle,
shadow, winter, address, balloon, biscuit, broccoli, calendar, column, cushion, dolphin, feather,
foreign, glacier, grammar, kitchen, library, luggage, machine, mystery, octopus, penguin, pyramid,
receipt, scissors, stomach, whistle, adventure, alligator, astronaut, avalanche, butterfly, chocolate,
crocodile, dinosaur, electricity, elephant, helicopter, lightning, microscope, mountain, pineapple,
submarine, telescope, volcano, giraffe, zebra, bear, wolf, fox, monkey, deer, dog, cat, horse, cow,
goat, sheep, camel, kangaroo, panda, rabbit"""

WORD_BANK = tuple(dict.fromkeys(WORDS.replace("\n", " ").replace(",", " ").split()))


def shuffled_word(word: str) -> str:
    """Return a shuffled spelling, retrying when it accidentally stays unchanged."""
    letters = list(word)
    for _ in range(12):
        random.shuffle(letters)
        candidate = "".join(letters)
        if candidate != word:
            return candidate
    return "".join(reversed(word))
