"""Figurer för spelkort (Knekt, Dam, Kung)"""

import pygame
from ..utils.konstanter import (
    HUD_FARG, FIGUR_ROD, FIGUR_BLA, GULD, SILVER, HAR_FARG, KONTUR, VIT
)


def rita_kung(surface: pygame.Surface, rect: pygame.Rect, ar_rod: bool) -> None:
    """Ritar en kung-figur"""
    x, y, bredd, hojd = rect
    centrum_x = x + bredd // 2

    klader_farg = FIGUR_ROD if ar_rod else FIGUR_BLA
    accent = GULD if ar_rod else SILVER

    # Krona
    krona_y = y + 8
    _rita_krona(surface, centrum_x, krona_y, accent, KONTUR)

    # Ansikte
    ansikte_y = y + 28
    pygame.draw.ellipse(surface, HUD_FARG,
                        (centrum_x - 12, ansikte_y, 24, 28))
    pygame.draw.ellipse(surface, KONTUR,
                        (centrum_x - 12, ansikte_y, 24, 28), 1)

    # Ögon
    pygame.draw.circle(surface, KONTUR, (centrum_x - 5, ansikte_y + 10), 2)
    pygame.draw.circle(surface, KONTUR, (centrum_x + 5, ansikte_y + 10), 2)

    # Mun
    pygame.draw.arc(surface, KONTUR,
                    (centrum_x - 5, ansikte_y + 14, 10, 8), 3.14, 6.28, 1)

    # Skägg
    pygame.draw.ellipse(surface, HAR_FARG,
                        (centrum_x - 10, ansikte_y + 20, 20, 12))

    # Kropp
    kropp_y = y + 55
    pygame.draw.rect(surface, klader_farg,
                     (centrum_x - 20, kropp_y, 40, 35))
    pygame.draw.rect(surface, KONTUR,
                     (centrum_x - 20, kropp_y, 40, 35), 1)

    # Detaljer på kläder
    pygame.draw.rect(surface, accent,
                     (centrum_x - 4, kropp_y, 8, 35))

    # Krage
    pygame.draw.polygon(surface, VIT, [
        (centrum_x - 15, kropp_y),
        (centrum_x, kropp_y + 10),
        (centrum_x + 15, kropp_y)
    ])
    pygame.draw.polygon(surface, KONTUR, [
        (centrum_x - 15, kropp_y),
        (centrum_x, kropp_y + 10),
        (centrum_x + 15, kropp_y)
    ], 1)


def rita_dam(surface: pygame.Surface, rect: pygame.Rect, ar_rod: bool) -> None:
    """Ritar en dam-figur"""
    x, y, bredd, hojd = rect
    centrum_x = x + bredd // 2

    klader_farg = FIGUR_ROD if ar_rod else FIGUR_BLA
    accent = GULD if ar_rod else SILVER

    # Liten krona/tiara
    krona_y = y + 5
    _rita_tiara(surface, centrum_x, krona_y, accent, KONTUR)

    # Hår
    har_y = y + 15
    pygame.draw.ellipse(surface, HAR_FARG,
                        (centrum_x - 18, har_y, 36, 25))

    # Ansikte
    ansikte_y = y + 22
    pygame.draw.ellipse(surface, HUD_FARG,
                        (centrum_x - 12, ansikte_y, 24, 28))
    pygame.draw.ellipse(surface, KONTUR,
                        (centrum_x - 12, ansikte_y, 24, 28), 1)

    # Ögon
    pygame.draw.ellipse(surface, KONTUR, (centrum_x - 7, ansikte_y + 8, 4, 3))
    pygame.draw.ellipse(surface, KONTUR, (centrum_x + 3, ansikte_y + 8, 4, 3))

    # Läppar
    pygame.draw.ellipse(surface, (180, 60, 60),
                        (centrum_x - 4, ansikte_y + 18, 8, 4))

    # Klänning
    klanning_y = y + 50
    pygame.draw.polygon(surface, klader_farg, [
        (centrum_x - 8, klanning_y),
        (centrum_x + 8, klanning_y),
        (centrum_x + 25, y + hojd),
        (centrum_x - 25, y + hojd)
    ])
    pygame.draw.polygon(surface, KONTUR, [
        (centrum_x - 8, klanning_y),
        (centrum_x + 8, klanning_y),
        (centrum_x + 25, y + hojd),
        (centrum_x - 25, y + hojd)
    ], 1)

    # Halsband
    pygame.draw.circle(surface, accent, (centrum_x, klanning_y - 2), 4)


def rita_knekt(surface: pygame.Surface, rect: pygame.Rect, ar_rod: bool) -> None:
    """Ritar en knekt-figur"""
    x, y, bredd, hojd = rect
    centrum_x = x + bredd // 2

    klader_farg = FIGUR_ROD if ar_rod else FIGUR_BLA
    accent = GULD if ar_rod else SILVER

    # Hatt
    hatt_y = y + 5
    pygame.draw.ellipse(surface, klader_farg,
                        (centrum_x - 15, hatt_y, 30, 12))
    pygame.draw.rect(surface, klader_farg,
                     (centrum_x - 12, hatt_y + 5, 24, 15))
    pygame.draw.ellipse(surface, KONTUR,
                        (centrum_x - 15, hatt_y, 30, 12), 1)

    # Fjäder på hatten
    pygame.draw.ellipse(surface, accent,
                        (centrum_x + 5, hatt_y - 8, 6, 18))
    pygame.draw.ellipse(surface, KONTUR,
                        (centrum_x + 5, hatt_y - 8, 6, 18), 1)

    # Ansikte
    ansikte_y = y + 25
    pygame.draw.ellipse(surface, HUD_FARG,
                        (centrum_x - 12, ansikte_y, 24, 28))
    pygame.draw.ellipse(surface, KONTUR,
                        (centrum_x - 12, ansikte_y, 24, 28), 1)

    # Ögon
    pygame.draw.circle(surface, KONTUR, (centrum_x - 5, ansikte_y + 10), 2)
    pygame.draw.circle(surface, KONTUR, (centrum_x + 5, ansikte_y + 10), 2)

    # Mun (litet leende)
    pygame.draw.arc(surface, KONTUR,
                    (centrum_x - 4, ansikte_y + 16, 8, 6), 3.14, 6.28, 1)

    # Kropp/tunika
    kropp_y = y + 53
    pygame.draw.rect(surface, klader_farg,
                     (centrum_x - 18, kropp_y, 36, 37))
    pygame.draw.rect(surface, KONTUR,
                     (centrum_x - 18, kropp_y, 36, 37), 1)

    # Bälte
    pygame.draw.rect(surface, accent,
                     (centrum_x - 18, kropp_y + 15, 36, 6))
    pygame.draw.rect(surface, KONTUR,
                     (centrum_x - 18, kropp_y + 15, 36, 6), 1)

    # Bältspänne
    pygame.draw.rect(surface, accent,
                     (centrum_x - 4, kropp_y + 13, 8, 10))
    pygame.draw.rect(surface, KONTUR,
                     (centrum_x - 4, kropp_y + 13, 8, 10), 1)


def _rita_krona(surface: pygame.Surface, x: int, y: int,
                farg: tuple, kontur: tuple) -> None:
    """Ritar en krona"""
    # Bas
    pygame.draw.rect(surface, farg, (x - 15, y + 8, 30, 8))

    # Spetsar
    punkter = [
        (x - 15, y + 8),
        (x - 15, y + 3),
        (x - 10, y + 8),
        (x - 5, y),
        (x, y + 8),
        (x + 5, y),
        (x + 10, y + 8),
        (x + 15, y + 3),
        (x + 15, y + 8)
    ]
    pygame.draw.polygon(surface, farg, punkter)
    pygame.draw.polygon(surface, kontur, punkter, 1)

    # Juveler
    pygame.draw.circle(surface, (200, 50, 50), (x - 10, y + 3), 2)
    pygame.draw.circle(surface, (50, 50, 200), (x, y + 2), 2)
    pygame.draw.circle(surface, (200, 50, 50), (x + 10, y + 3), 2)


def _rita_tiara(surface: pygame.Surface, x: int, y: int,
                farg: tuple, kontur: tuple) -> None:
    """Ritar en tiara/liten krona"""
    punkter = [
        (x - 12, y + 10),
        (x - 12, y + 5),
        (x - 6, y + 8),
        (x, y),
        (x + 6, y + 8),
        (x + 12, y + 5),
        (x + 12, y + 10)
    ]
    pygame.draw.polygon(surface, farg, punkter)
    pygame.draw.polygon(surface, kontur, punkter, 1)

    # Juvel
    pygame.draw.circle(surface, (200, 50, 50), (x, y + 3), 3)
    pygame.draw.circle(surface, kontur, (x, y + 3), 3, 1)


def rita_figur(surface: pygame.Surface, typ: str, rect: pygame.Rect, ar_rod: bool) -> None:
    """Ritar en figur baserat på typ"""
    if typ == 'K':
        rita_kung(surface, rect, ar_rod)
    elif typ == 'Q':
        rita_dam(surface, rect, ar_rod)
    elif typ == 'J':
        rita_knekt(surface, rect, ar_rod)
