"""Kortgenerator - skapar grafiska representationer av spelkort"""

import pygame
from typing import Dict, Tuple
from ..models.kort import Kort, Farg
from ..utils.konstanter import (
    KORT_BREDD, KORT_HOJD, KORT_RADIE,
    SYMBOL_LITEN, SYMBOL_MELLAN, SYMBOL_STOR,
    SYMBOL_POSITIONER, VARDE_NAMN,
    VIT, SVART, ROD, KORT_KANT,
    BAKSIDA_BLA, BAKSIDA_LJUS, BAKSIDA_KANT
)
from .symboler import rita_symbol
from .figurer import rita_figur


class Kortgenerator:
    """Genererar och cachar kortgrafik"""

    def __init__(self):
        self.cache: Dict[Tuple[str, int], pygame.Surface] = {}
        self.baksida_cache: pygame.Surface = None
        self.font_stor: pygame.font.Font = None
        self.font_liten: pygame.font.Font = None
        self._initiera_fonter()

    def _initiera_fonter(self) -> None:
        """Initierar fonter för kortvärden"""
        pygame.font.init()
        self.font_stor = pygame.font.SysFont('Arial', 20, bold=True)
        self.font_liten = pygame.font.SysFont('Arial', 14, bold=True)

    def hamta_kort_surface(self, kort: Kort) -> pygame.Surface:
        """Hämtar (eller skapar) surface för ett kort"""
        if not kort.synlig:
            return self.hamta_baksida()

        nyckel = (kort.farg.value, kort.varde)
        if nyckel not in self.cache:
            self.cache[nyckel] = self._skapa_kort_surface(kort)
        return self.cache[nyckel]

    def hamta_baksida(self) -> pygame.Surface:
        """Hämtar (eller skapar) baksidans surface"""
        if self.baksida_cache is None:
            self.baksida_cache = self._skapa_baksida()
        return self.baksida_cache

    def _skapa_kort_surface(self, kort: Kort) -> pygame.Surface:
        """Skapar en surface för ett kort"""
        surface = pygame.Surface((KORT_BREDD, KORT_HOJD), pygame.SRCALPHA)

        # Rita kortets bakgrund med rundade hörn
        pygame.draw.rect(surface, VIT,
                         (0, 0, KORT_BREDD, KORT_HOJD),
                         border_radius=KORT_RADIE)
        pygame.draw.rect(surface, KORT_KANT,
                         (0, 0, KORT_BREDD, KORT_HOJD),
                         width=1, border_radius=KORT_RADIE)

        # Bestäm textfärg
        text_farg = ROD if kort.ar_rod() else SVART

        # Rita värde och symbol i hörnen
        self._rita_horn(surface, kort, text_farg)

        # Rita kortets innehåll
        if kort.ar_figur():
            self._rita_figur_kort(surface, kort)
        else:
            self._rita_nummer_kort(surface, kort)

        return surface

    def _rita_horn(self, surface: pygame.Surface, kort: Kort, farg: tuple) -> None:
        """Ritar värde och symbol i kortets hörn"""
        varde_str = VARDE_NAMN.get(kort.varde, str(kort.varde))

        # Övre vänstra hörnet
        varde_text = self.font_stor.render(varde_str, True, farg)
        surface.blit(varde_text, (6, 5))
        rita_symbol(surface, kort.farg.value, 15, 32, SYMBOL_LITEN, False)

        # Nedre högra hörnet (roterat)
        varde_text_rot = pygame.transform.rotate(varde_text, 180)
        surface.blit(varde_text_rot, (KORT_BREDD - 6 - varde_text.get_width(),
                                       KORT_HOJD - 5 - varde_text.get_height()))
        rita_symbol(surface, kort.farg.value,
                    KORT_BREDD - 15, KORT_HOJD - 32, SYMBOL_LITEN, True)

    def _rita_nummer_kort(self, surface: pygame.Surface, kort: Kort) -> None:
        """Ritar ett nummerkort (2-10, ess)"""
        centrum_x = KORT_BREDD // 2
        centrum_y = KORT_HOJD // 2

        if kort.varde == 1:
            # Ess - stor symbol i mitten
            rita_symbol(surface, kort.farg.value,
                        centrum_x, centrum_y, SYMBOL_STOR, False)
        else:
            # 2-10: Rita symboler enligt positioner
            positioner = SYMBOL_POSITIONER.get(kort.varde, [])
            for x_off, y_off, upp_ner in positioner:
                rita_symbol(surface, kort.farg.value,
                            centrum_x + x_off, centrum_y + y_off,
                            SYMBOL_MELLAN, upp_ner)

    def _rita_figur_kort(self, surface: pygame.Surface, kort: Kort) -> None:
        """Ritar ett figurkort (J, Q, K)"""
        typ = VARDE_NAMN.get(kort.varde, '')
        ar_rod = kort.ar_rod()

        # Figur-rektangel (centrerad på kortet)
        figur_bredd = 50
        figur_hojd = 90
        figur_x = (KORT_BREDD - figur_bredd) // 2
        figur_y = (KORT_HOJD - figur_hojd) // 2

        rect = pygame.Rect(figur_x, figur_y, figur_bredd, figur_hojd)
        rita_figur(surface, typ, rect, ar_rod)

    def _skapa_baksida(self) -> pygame.Surface:
        """Skapar baksidans surface"""
        surface = pygame.Surface((KORT_BREDD, KORT_HOJD), pygame.SRCALPHA)

        # Vit bakgrund med rundade hörn
        pygame.draw.rect(surface, VIT,
                         (0, 0, KORT_BREDD, KORT_HOJD),
                         border_radius=KORT_RADIE)

        # Blå inre rektangel
        margin = 5
        pygame.draw.rect(surface, BAKSIDA_BLA,
                         (margin, margin,
                          KORT_BREDD - 2 * margin, KORT_HOJD - 2 * margin),
                         border_radius=4)

        # Rutmönster
        rut_storlek = 8
        for y in range(margin + 4, KORT_HOJD - margin - 4, rut_storlek):
            for x in range(margin + 4, KORT_BREDD - margin - 4, rut_storlek):
                rad = (y - margin) // rut_storlek
                if (x - margin) // rut_storlek % 2 == rad % 2:
                    pygame.draw.rect(surface, BAKSIDA_LJUS,
                                     (x, y, rut_storlek - 1, rut_storlek - 1))

        # Kantlinje
        pygame.draw.rect(surface, BAKSIDA_KANT,
                         (margin, margin,
                          KORT_BREDD - 2 * margin, KORT_HOJD - 2 * margin),
                         width=2, border_radius=4)

        # Yttre kant
        pygame.draw.rect(surface, KORT_KANT,
                         (0, 0, KORT_BREDD, KORT_HOJD),
                         width=1, border_radius=KORT_RADIE)

        return surface

    def rensa_cache(self) -> None:
        """Rensar cachade surfaces"""
        self.cache.clear()
        self.baksida_cache = None
