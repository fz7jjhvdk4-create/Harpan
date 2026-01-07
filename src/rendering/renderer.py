"""Renderer - ritar hela spelplanen"""

import pygame
from typing import List, Optional, Tuple
from ..models.kort import Kort
from ..game.spelmotor import Spelmotor
from ..utils.konstanter import (
    SKARM_BREDD, SKARM_HOJD,
    KORT_BREDD, KORT_HOJD,
    KORT_OFFSET_DOLT, KORT_OFFSET_SYNLIG,
    TABLEAU_START_X, TABLEAU_START_Y, TABLEAU_MELLANRUM,
    FOUNDATION_START_X, FOUNDATION_START_Y, FOUNDATION_MELLANRUM,
    STOCK_X, STOCK_Y, AVLAGG_X, AVLAGG_Y,
    BAKGRUND, PLATSHALLARE, PLATSHALLARE_KANT, VIT, SVART, HIGHLIGHT_GILTIG
)
from .kortgenerator import Kortgenerator


class Renderer:
    """Huvudrenderer för spelplanen"""

    def __init__(self, skarmen: pygame.Surface):
        self.skarmen = skarmen
        self.kortgen = Kortgenerator()
        self.font = None
        self._initiera_font()

    def _initiera_font(self) -> None:
        """Initierar fonter"""
        pygame.font.init()
        self.font = pygame.font.SysFont('Arial', 16)
        self.font_stor = pygame.font.SysFont('Arial', 24, bold=True)

    def rita(self, spel: Spelmotor, drag_kort: Optional[List[Kort]] = None,
             drag_pos: Optional[Tuple[int, int]] = None) -> None:
        """Ritar hela spelplanen"""
        # Bakgrund
        self.skarmen.fill(BAKGRUND)

        # Rita foundations
        self._rita_foundations(spel)

        # Rita stock och avlägg
        self._rita_stock(spel)

        # Rita tableau
        self._rita_tableau(spel)

        # Rita knappar
        self._rita_knappar(spel)

        # Rita kort som dras
        if drag_kort and drag_pos:
            self._rita_drag_kort(drag_kort, drag_pos)

        # Rita vinstmeddelande
        if spel.ar_vunnet():
            self._rita_vinst()

    def _rita_foundations(self, spel: Spelmotor) -> None:
        """Ritar foundations"""
        for i, foundation in enumerate(spel.foundations):
            x = FOUNDATION_START_X + i * FOUNDATION_MELLANRUM
            y = FOUNDATION_START_Y

            # Rita platshållare
            self._rita_platshallare(x, y, "A")

            # Rita översta kortet
            if not foundation.ar_tom():
                kort = foundation.oversta_kort()
                if kort:
                    kort_surface = self.kortgen.hamta_kort_surface(kort)
                    self.skarmen.blit(kort_surface, (x, y))

    def _rita_stock(self, spel: Spelmotor) -> None:
        """Ritar stock och avlägg (tre kort synliga)"""
        # Platshållare för stock
        self._rita_platshallare(STOCK_X, STOCK_Y)

        # Rita stocken
        if not spel.stock.stock_tom():
            baksida = self.kortgen.hamta_baksida()
            self.skarmen.blit(baksida, (STOCK_X, STOCK_Y))
        else:
            # Tom stock - visa återställningsymbol
            self._rita_aterstall_symbol(STOCK_X, STOCK_Y)

        # Platshållare för avlägg
        self._rita_platshallare(AVLAGG_X, AVLAGG_Y)

        # Rita avlägget - visa upp till 3 kort med offset
        if not spel.stock.avlagg_tom():
            avlagg = spel.stock.avlagg
            # Visa de senaste 3 korten (eller färre om det finns färre)
            start_index = max(0, len(avlagg) - 3)
            kort_att_visa = avlagg[start_index:]

            for i, kort in enumerate(kort_att_visa):
                x_offset = i * 25  # Horisontell offset för varje kort
                kort_surface = self.kortgen.hamta_kort_surface(kort)
                self.skarmen.blit(kort_surface, (AVLAGG_X + x_offset, AVLAGG_Y))

    def _rita_tableau(self, spel: Spelmotor) -> None:
        """Ritar tableau-kolumner"""
        for i, kolumn in enumerate(spel.tableau):
            x = TABLEAU_START_X + i * TABLEAU_MELLANRUM
            y = TABLEAU_START_Y

            # Rita platshållare om tom
            if kolumn.ar_tom():
                self._rita_platshallare(x, y, "K")
            else:
                # Rita alla kort i kolumnen
                y_offset = 0
                for kort in kolumn.kort:
                    kort_surface = self.kortgen.hamta_kort_surface(kort)
                    self.skarmen.blit(kort_surface, (x, y + y_offset))

                    if kort.synlig:
                        y_offset += KORT_OFFSET_SYNLIG
                    else:
                        y_offset += KORT_OFFSET_DOLT

    def _rita_platshallare(self, x: int, y: int, text: str = "") -> None:
        """Ritar en platshållare för kort"""
        pygame.draw.rect(self.skarmen, PLATSHALLARE,
                         (x, y, KORT_BREDD, KORT_HOJD),
                         border_radius=8)
        pygame.draw.rect(self.skarmen, PLATSHALLARE_KANT,
                         (x, y, KORT_BREDD, KORT_HOJD),
                         width=2, border_radius=8)

        if text:
            text_surface = self.font_stor.render(text, True, PLATSHALLARE_KANT)
            text_rect = text_surface.get_rect(center=(x + KORT_BREDD // 2,
                                                       y + KORT_HOJD // 2))
            self.skarmen.blit(text_surface, text_rect)

    def _rita_aterstall_symbol(self, x: int, y: int) -> None:
        """Ritar en återställningssymbol (cirkulär pil)"""
        centrum_x = x + KORT_BREDD // 2
        centrum_y = y + KORT_HOJD // 2

        pygame.draw.arc(self.skarmen, PLATSHALLARE_KANT,
                        (centrum_x - 20, centrum_y - 20, 40, 40),
                        0.5, 5.5, 3)
        # Pilspets
        pygame.draw.polygon(self.skarmen, PLATSHALLARE_KANT, [
            (centrum_x + 15, centrum_y - 12),
            (centrum_x + 25, centrum_y - 5),
            (centrum_x + 15, centrum_y + 2)
        ])

    def _rita_knappar(self, spel: Spelmotor) -> None:
        """Ritar knappar (Nytt spel, Ångra)"""
        # Nytt spel-knapp
        knapp_x = SKARM_BREDD - 180
        knapp_y = 30
        pygame.draw.rect(self.skarmen, (50, 120, 50),
                         (knapp_x, knapp_y, 80, 35),
                         border_radius=5)
        pygame.draw.rect(self.skarmen, (30, 80, 30),
                         (knapp_x, knapp_y, 80, 35),
                         width=2, border_radius=5)
        text = self.font.render("Nytt spel", True, VIT)
        self.skarmen.blit(text, (knapp_x + 8, knapp_y + 8))

        # Ångra-knapp
        knapp_x = SKARM_BREDD - 90
        angra_farg = (100, 100, 150) if spel.kan_angra() else (80, 80, 80)
        pygame.draw.rect(self.skarmen, angra_farg,
                         (knapp_x, knapp_y, 70, 35),
                         border_radius=5)
        pygame.draw.rect(self.skarmen, (60, 60, 100),
                         (knapp_x, knapp_y, 70, 35),
                         width=2, border_radius=5)
        text = self.font.render("Ångra", True, VIT)
        self.skarmen.blit(text, (knapp_x + 14, knapp_y + 8))

    def _rita_drag_kort(self, kort_lista: List[Kort], pos: Tuple[int, int]) -> None:
        """Ritar kort som dras med musen"""
        x, y = pos
        y_offset = 0
        for kort in kort_lista:
            kort.synlig = True  # Visa alltid kort som dras
            kort_surface = self.kortgen.hamta_kort_surface(kort)
            self.skarmen.blit(kort_surface, (x, y + y_offset))
            y_offset += KORT_OFFSET_SYNLIG

    def _rita_vinst(self) -> None:
        """Ritar vinstmeddelande"""
        # Halvtransparent overlay
        overlay = pygame.Surface((SKARM_BREDD, SKARM_HOJD), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.skarmen.blit(overlay, (0, 0))

        # Vinsttext
        font_vinst = pygame.font.SysFont('Arial', 60, bold=True)
        text = font_vinst.render("GRATTIS!", True, (255, 215, 0))
        text_rect = text.get_rect(center=(SKARM_BREDD // 2, SKARM_HOJD // 2 - 30))
        self.skarmen.blit(text, text_rect)

        text2 = self.font_stor.render("Du har vunnit!", True, VIT)
        text2_rect = text2.get_rect(center=(SKARM_BREDD // 2, SKARM_HOJD // 2 + 30))
        self.skarmen.blit(text2, text2_rect)

        text3 = self.font.render("Klicka 'Nytt spel' för att spela igen", True, VIT)
        text3_rect = text3.get_rect(center=(SKARM_BREDD // 2, SKARM_HOJD // 2 + 70))
        self.skarmen.blit(text3, text3_rect)

    # Hjälpmetoder för positionsberäkning

    def hamta_kort_rect(self, typ: str, stapel_index: int,
                        kort_index: int, spel: Spelmotor) -> pygame.Rect:
        """Beräknar rektangel för ett kort"""
        if typ == "tableau":
            x = TABLEAU_START_X + stapel_index * TABLEAU_MELLANRUM
            y = TABLEAU_START_Y
            kolumn = spel.tableau[stapel_index]
            for i in range(kort_index):
                if kolumn.kort[i].synlig:
                    y += KORT_OFFSET_SYNLIG
                else:
                    y += KORT_OFFSET_DOLT
            return pygame.Rect(x, y, KORT_BREDD, KORT_HOJD)

        elif typ == "foundation":
            x = FOUNDATION_START_X + stapel_index * FOUNDATION_MELLANRUM
            y = FOUNDATION_START_Y
            return pygame.Rect(x, y, KORT_BREDD, KORT_HOJD)

        elif typ == "avlagg":
            return pygame.Rect(AVLAGG_X, AVLAGG_Y, KORT_BREDD, KORT_HOJD)

        elif typ == "stock":
            return pygame.Rect(STOCK_X, STOCK_Y, KORT_BREDD, KORT_HOJD)

        return pygame.Rect(0, 0, 0, 0)

    def hamta_nytt_spel_rect(self) -> pygame.Rect:
        """Returnerar rektangel för 'Nytt spel'-knappen"""
        return pygame.Rect(SKARM_BREDD - 180, 30, 80, 35)

    def hamta_angra_rect(self) -> pygame.Rect:
        """Returnerar rektangel för 'Ångra'-knappen"""
        return pygame.Rect(SKARM_BREDD - 90, 30, 70, 35)
