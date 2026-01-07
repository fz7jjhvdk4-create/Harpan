"""Symboler för spelkort (hjärta, ruter, spader, klöver)"""

import pygame
import math
from ..utils.konstanter import ROD, SVART


def rita_hjarta(surface: pygame.Surface, x: int, y: int, storlek: int,
                farg: tuple = ROD, upp_och_ner: bool = False) -> None:
    """Ritar ett hjärta"""
    if upp_och_ner:
        # Rotera 180 grader
        _rita_hjarta_impl(surface, x, y, storlek, farg, roterad=True)
    else:
        _rita_hjarta_impl(surface, x, y, storlek, farg, roterad=False)


def _rita_hjarta_impl(surface: pygame.Surface, x: int, y: int, storlek: int,
                      farg: tuple, roterad: bool) -> None:
    """Intern implementation för hjärta"""
    # Skala faktorer
    s = storlek / 20.0

    if roterad:
        # Uppochnervänt hjärta
        # Två cirklar uppe
        r = int(5 * s)
        pygame.draw.circle(surface, farg, (int(x - 4 * s), int(y + 3 * s)), r)
        pygame.draw.circle(surface, farg, (int(x + 4 * s), int(y + 3 * s)), r)
        # Triangel ner
        punkter = [
            (x, int(y - 10 * s)),
            (int(x - 9 * s), int(y + 3 * s)),
            (int(x + 9 * s), int(y + 3 * s))
        ]
        pygame.draw.polygon(surface, farg, punkter)
    else:
        # Normalt hjärta
        # Två cirklar uppe
        r = int(5 * s)
        pygame.draw.circle(surface, farg, (int(x - 4 * s), int(y - 3 * s)), r)
        pygame.draw.circle(surface, farg, (int(x + 4 * s), int(y - 3 * s)), r)
        # Triangel ner
        punkter = [
            (x, int(y + 10 * s)),
            (int(x - 9 * s), int(y - 3 * s)),
            (int(x + 9 * s), int(y - 3 * s))
        ]
        pygame.draw.polygon(surface, farg, punkter)


def rita_ruter(surface: pygame.Surface, x: int, y: int, storlek: int,
               farg: tuple = ROD, upp_och_ner: bool = False) -> None:
    """Ritar en ruter (romb)"""
    s = storlek / 20.0
    halv_b = int(7 * s)
    halv_h = int(10 * s)

    punkter = [
        (x, y - halv_h),      # Topp
        (x + halv_b, y),      # Höger
        (x, y + halv_h),      # Botten
        (x - halv_b, y)       # Vänster
    ]
    pygame.draw.polygon(surface, farg, punkter)


def rita_spader(surface: pygame.Surface, x: int, y: int, storlek: int,
                farg: tuple = SVART, upp_och_ner: bool = False) -> None:
    """Ritar en spader"""
    if upp_och_ner:
        _rita_spader_impl(surface, x, y, storlek, farg, roterad=True)
    else:
        _rita_spader_impl(surface, x, y, storlek, farg, roterad=False)


def _rita_spader_impl(surface: pygame.Surface, x: int, y: int, storlek: int,
                      farg: tuple, roterad: bool) -> None:
    """Intern implementation för spader"""
    s = storlek / 20.0

    if roterad:
        # Uppochnervända spader
        # Två cirklar nere
        r = int(5 * s)
        pygame.draw.circle(surface, farg, (int(x - 4 * s), int(y - 1 * s)), r)
        pygame.draw.circle(surface, farg, (int(x + 4 * s), int(y - 1 * s)), r)
        # Triangel upp
        punkter = [
            (x, int(y + 8 * s)),
            (int(x - 9 * s), int(y - 1 * s)),
            (int(x + 9 * s), int(y - 1 * s))
        ]
        pygame.draw.polygon(surface, farg, punkter)
        # Stjälk
        pygame.draw.polygon(surface, farg, [
            (int(x - 3 * s), int(y - 4 * s)),
            (int(x + 3 * s), int(y - 4 * s)),
            (int(x + 4 * s), int(y - 10 * s)),
            (int(x - 4 * s), int(y - 10 * s))
        ])
    else:
        # Normal spader
        # Två cirklar uppe
        r = int(5 * s)
        pygame.draw.circle(surface, farg, (int(x - 4 * s), int(y + 1 * s)), r)
        pygame.draw.circle(surface, farg, (int(x + 4 * s), int(y + 1 * s)), r)
        # Triangel upp
        punkter = [
            (x, int(y - 8 * s)),
            (int(x - 9 * s), int(y + 1 * s)),
            (int(x + 9 * s), int(y + 1 * s))
        ]
        pygame.draw.polygon(surface, farg, punkter)
        # Stjälk
        pygame.draw.polygon(surface, farg, [
            (int(x - 3 * s), int(y + 4 * s)),
            (int(x + 3 * s), int(y + 4 * s)),
            (int(x + 4 * s), int(y + 10 * s)),
            (int(x - 4 * s), int(y + 10 * s))
        ])


def rita_klover(surface: pygame.Surface, x: int, y: int, storlek: int,
                farg: tuple = SVART, upp_och_ner: bool = False) -> None:
    """Ritar en klöver"""
    if upp_och_ner:
        _rita_klover_impl(surface, x, y, storlek, farg, roterad=True)
    else:
        _rita_klover_impl(surface, x, y, storlek, farg, roterad=False)


def _rita_klover_impl(surface: pygame.Surface, x: int, y: int, storlek: int,
                      farg: tuple, roterad: bool) -> None:
    """Intern implementation för klöver"""
    s = storlek / 20.0
    r = int(5 * s)

    if roterad:
        # Uppochnervänd klöver
        # Tre cirklar
        pygame.draw.circle(surface, farg, (x, int(y + 4 * s)), r)
        pygame.draw.circle(surface, farg, (int(x - 5 * s), int(y - 2 * s)), r)
        pygame.draw.circle(surface, farg, (int(x + 5 * s), int(y - 2 * s)), r)
        # Stjälk
        pygame.draw.polygon(surface, farg, [
            (int(x - 3 * s), int(y - 5 * s)),
            (int(x + 3 * s), int(y - 5 * s)),
            (int(x + 4 * s), int(y - 10 * s)),
            (int(x - 4 * s), int(y - 10 * s))
        ])
    else:
        # Normal klöver
        # Tre cirklar
        pygame.draw.circle(surface, farg, (x, int(y - 4 * s)), r)
        pygame.draw.circle(surface, farg, (int(x - 5 * s), int(y + 2 * s)), r)
        pygame.draw.circle(surface, farg, (int(x + 5 * s), int(y + 2 * s)), r)
        # Stjälk
        pygame.draw.polygon(surface, farg, [
            (int(x - 3 * s), int(y + 5 * s)),
            (int(x + 3 * s), int(y + 5 * s)),
            (int(x + 4 * s), int(y + 10 * s)),
            (int(x - 4 * s), int(y + 10 * s))
        ])


def rita_symbol(surface: pygame.Surface, farg_namn: str, x: int, y: int,
                storlek: int, upp_och_ner: bool = False) -> None:
    """Ritar en symbol baserat på färgnamn"""
    if farg_namn == "hjärtar":
        rita_hjarta(surface, x, y, storlek, ROD, upp_och_ner)
    elif farg_namn == "ruter":
        rita_ruter(surface, x, y, storlek, ROD, upp_och_ner)
    elif farg_namn == "spader":
        rita_spader(surface, x, y, storlek, SVART, upp_och_ner)
    elif farg_namn == "klöver":
        rita_klover(surface, x, y, storlek, SVART, upp_och_ner)
