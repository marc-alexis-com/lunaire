"""The fifteen inks. A color is its number in the palette."""

PALETTE = [
    "f3e3bd",  # CREAM
    "e5557f",  # PINK
    "d62f1e",  # RED
    "f0ae22",  # YELLOW
    "4c9a4a",  # GREEN
    "1d5a41",  # DARK_GREEN
    "2e57a0",  # BLUE
    "7d4f93",  # PURPLE
    "cfd9c8",  # PALE
    "f5a9bb",  # LIGHT_PINK
    "1b1512",  # BLACK
    "a9c7d4",  # LIGHT_BLUE
    "e07a2a",  # ORANGE
    "172a52",  # NAVY
    "5b3423",  # BROWN
]
CREAM, PINK, RED, YELLOW, GREEN = range(0, 5)
DARK_GREEN, BLUE, PURPLE, PALE, LIGHT_PINK = range(5, 10)
BLACK, LIGHT_BLUE, ORANGE, NAVY, BROWN = range(10, 15)
INK = "1b1512"  # the black of the key lines
NOTHING = 255  # no ink here
