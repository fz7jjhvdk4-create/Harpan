"""Konstanter för Klondike Patiens"""

from enum import Enum

# Skärmstorlek
SKARM_BREDD = 1000
SKARM_HOJD = 700
FPS = 60

# Kortstorlekar
KORT_BREDD = 100
KORT_HOJD = 140
KORT_RADIE = 8  # Rundade hörn

# Symbolstorlekar
SYMBOL_LITEN = 14   # I hörnen
SYMBOL_MELLAN = 18  # På kortet
SYMBOL_STOR = 50    # För ess

# Stapeloffsets
KORT_OFFSET_DOLT = 5       # Dolda kort i tableau
KORT_OFFSET_SYNLIG = 25    # Synliga kort i tableau

# Layout-positioner
TABLEAU_START_X = 50
TABLEAU_START_Y = 200
TABLEAU_MELLANRUM = 130

FOUNDATION_START_X = 480
FOUNDATION_START_Y = 30
FOUNDATION_MELLANRUM = 120

STOCK_X = 50
STOCK_Y = 30
AVLAGG_X = 180
AVLAGG_Y = 30

# Färger (RGB)
BAKGRUND = (34, 139, 34)         # Grönt bord
VIT = (255, 255, 255)
SVART = (30, 30, 30)
ROD = (200, 30, 30)
MORK_ROD = (160, 20, 20)

# Kortfärger
KORT_VIT = (255, 255, 255)
KORT_KANT = (200, 200, 200)

# Baksida
BAKSIDA_BLA = (30, 60, 150)
BAKSIDA_LJUS = (50, 80, 180)
BAKSIDA_KANT = (20, 40, 100)

# Platshållare
PLATSHALLARE = (25, 100, 25)
PLATSHALLARE_KANT = (35, 120, 35)

# Highlight
HIGHLIGHT = (255, 255, 100, 128)
HIGHLIGHT_GILTIG = (100, 255, 100, 128)

# Figurfärger
HUD_FARG = (255, 220, 185)
FIGUR_ROD = (180, 40, 40)
FIGUR_BLA = (40, 60, 120)
GULD = (255, 200, 50)
SILVER = (200, 200, 220)
HAR_FARG = (60, 40, 20)
KONTUR = (40, 40, 40)

# Kortvärden
VARDE_NAMN = {
    1: 'A',
    11: 'J',
    12: 'Q',
    13: 'K'
}

# Symbolpositioner för varje kortvärde (relativa till kortets centrum)
# Format: (x_offset, y_offset, upp_och_ner)
SYMBOL_POSITIONER = {
    1: [(0, 0, False)],  # Ess - stor symbol i mitten

    2: [(0, -40, False),
        (0, 40, True)],

    3: [(0, -40, False),
        (0, 0, False),
        (0, 40, True)],

    4: [(-18, -35, False), (18, -35, False),
        (-18, 35, True), (18, 35, True)],

    5: [(-18, -35, False), (18, -35, False),
        (0, 0, False),
        (-18, 35, True), (18, 35, True)],

    6: [(-18, -35, False), (18, -35, False),
        (-18, 0, False), (18, 0, False),
        (-18, 35, True), (18, 35, True)],

    7: [(-18, -35, False), (18, -35, False),
        (0, -17, False),
        (-18, 0, False), (18, 0, False),
        (-18, 35, True), (18, 35, True)],

    8: [(-18, -40, False), (18, -40, False),
        (0, -20, False),
        (-18, 0, False), (18, 0, False),
        (0, 20, True),
        (-18, 40, True), (18, 40, True)],

    9: [(-18, -40, False), (18, -40, False),
        (-18, -13, False), (18, -13, False),
        (0, 0, False),
        (-18, 13, True), (18, 13, True),
        (-18, 40, True), (18, 40, True)],

    10: [(-18, -42, False), (18, -42, False),
         (0, -28, False),
         (-18, -14, False), (18, -14, False),
         (-18, 14, True), (18, 14, True),
         (0, 28, True),
         (-18, 42, True), (18, 42, True)],
}
