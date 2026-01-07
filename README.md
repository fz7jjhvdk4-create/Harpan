# Klondike Patiens

Ett klassiskt Klondike patiensespel med handritade kort i Python och pygame.

## Funktioner

- Klassisk Klondike-spellogik med 7 kolumner och 4 grundstaplar
- Handritade kortsymboler (hjärta, ruter, spader, klöver)
- Antal symboler motsvarar kortets värde (t.ex. hjärter 5 har 5 hjärtan)
- Klassiska figurkort (knekt, dam, kung) med geometriska illustrationer
- Drag-and-drop för att flytta kort
- Dubbelklick för automatisk flytt till foundation
- Ångra-funktion
- Klassisk blå kortbaksida med rutmönster

## Installation

### Krav
- Python 3.10-3.12 (rekommenderas)
- pygame 2.5.0 eller senare

**OBS:** Python 3.14 stöds inte av pygame ännu. Installera en äldre version:

```bash
# macOS med Homebrew
brew install python@3.12

# Eller ladda ner från python.org
# https://www.python.org/downloads/
```

### Installera beroenden

```bash
# Med Python 3.12
python3.12 -m pip install pygame

# Eller med standard Python (om 3.10-3.12)
pip install -r requirements.txt
```

## Köra spelet

```bash
python3.12 main.py
# eller
python main.py
```

## Kontroller

| Kontroll | Funktion |
|----------|----------|
| Klicka och dra | Flytta kort |
| Dubbelklick | Auto-flytta till foundation |
| Klick på stock | Dra nytt kort |
| N | Nytt spel |
| Z / U | Ångra |
| ESC | Avbryt pågående drag |

## Spelregler (Klondike)

### Mål
Bygg upp alla fyra grundstaplar (foundations) från ess till kung i samma färg.

### Tableau (spelplanen)
- 7 kolumner med 1-7 kort
- Kort kan placeras i fallande ordning med alternerande färger
- Endast kungar kan placeras på tomma kolumner

### Foundations
- Bygg upp från ess till kung
- Samma färg (t.ex. alla hjärtan)

### Stock
- Klicka för att dra kort till avlägget
- När stocken är tom, klicka för att vända tillbaka avlägget

## Projektstruktur

```
klondike_patiens/
├── main.py                 # Startpunkt
├── requirements.txt        # Beroenden
├── README.md              # Denna fil
└── src/
    ├── models/            # Datamodeller (kort, kortlek, staplar)
    ├── game/              # Spellogik (regler, undo)
    ├── rendering/         # Grafik (symboler, figurer, renderer)
    ├── ui/                # Interaktion (drag-drop, events)
    └── utils/             # Konstanter
```

## Licens

MIT License
