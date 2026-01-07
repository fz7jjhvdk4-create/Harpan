#!/usr/bin/env python3
"""
Klondike Patiens
================
Ett klassiskt patiensespel med handritade kort.

Kontroller:
- Klicka och dra för att flytta kort
- Dubbelklicka för att automatiskt flytta till foundation
- Klicka på stocken för att dra nytt kort
- N eller 'Nytt spel'-knappen för att starta om
- Z/U eller 'Ångra'-knappen för att ångra senaste drag
- ESC för att avbryta pågående drag
"""

import pygame
import sys
import os

# Lägg till src-mappen i path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.game.spelmotor import Spelmotor
from src.rendering.renderer import Renderer
from src.ui.handlers import EventHandler
from src.utils.konstanter import SKARM_BREDD, SKARM_HOJD, FPS


def main():
    """Huvudfunktion - startar spelet"""
    # Initiera pygame
    pygame.init()
    pygame.display.set_caption("Klondike Patiens")

    # Skapa fönster
    skarmen = pygame.display.set_mode((SKARM_BREDD, SKARM_HOJD))

    # Skapa spelkomponenter
    spel = Spelmotor()
    renderer = Renderer(skarmen)
    handler = EventHandler(spel, renderer)

    # Starta nytt spel
    spel.nytt_spel()

    # Klocka för FPS-kontroll
    klocka = pygame.time.Clock()

    # Huvudloop
    korande = True
    while korande:
        # Hantera events
        for event in pygame.event.get():
            if handler.hantera(event):
                korande = False

        # Hämta drag-info för rendering
        drag_kort, drag_pos = handler.uppdatera()

        # Rita
        renderer.rita(spel, drag_kort, drag_pos)

        # Uppdatera skärmen
        pygame.display.flip()

        # Begränsa FPS
        klocka.tick(FPS)

    # Avsluta
    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
