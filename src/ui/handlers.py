"""Event-hantering för Klondike Patiens"""

import pygame
import time
from typing import Optional, Tuple
from ..game.spelmotor import Spelmotor
from ..rendering.renderer import Renderer
from ..utils.konstanter import (
    KORT_BREDD, KORT_HOJD,
    STOCK_X, STOCK_Y, AVLAGG_X, AVLAGG_Y,
    SKARM_BREDD
)
from .drag_drop import DragDrop


class EventHandler:
    """Hanterar alla användarinteraktioner"""

    def __init__(self, spel: Spelmotor, renderer: Renderer):
        self.spel = spel
        self.renderer = renderer
        self.drag_drop = DragDrop(spel)
        self.senaste_klick_tid = 0
        self.senaste_klick_pos = (0, 0)
        self.dubbelklick_tid = 0.3  # sekunder

    def hantera(self, event: pygame.event.Event) -> bool:
        """Hanterar ett pygame-event. Returnerar True om spelet ska avslutas."""
        if event.type == pygame.QUIT:
            return True

        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Vänsterklick
                self._hantera_musklick(event.pos)

        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1:
                self._hantera_mussläpp(event.pos)

        elif event.type == pygame.MOUSEMOTION:
            pass  # Drag hanteras i game loop

        elif event.type == pygame.KEYDOWN:
            self._hantera_tangent(event.key)

        return False

    def _hantera_musklick(self, pos: Tuple[int, int]) -> None:
        """Hanterar musklick"""
        mus_x, mus_y = pos
        nuvarande_tid = time.time()

        # Kolla knappar först
        if self._kolla_knappar(mus_x, mus_y):
            return

        # Kolla om det är ett dubbelklick
        ar_dubbelklick = (
            nuvarande_tid - self.senaste_klick_tid < self.dubbelklick_tid and
            abs(mus_x - self.senaste_klick_pos[0]) < 10 and
            abs(mus_y - self.senaste_klick_pos[1]) < 10
        )

        self.senaste_klick_tid = nuvarande_tid
        self.senaste_klick_pos = pos

        # Kolla stock
        stock_rect = pygame.Rect(STOCK_X, STOCK_Y, KORT_BREDD, KORT_HOJD)
        if stock_rect.collidepoint(mus_x, mus_y):
            self.spel.dra_fran_stock()
            return

        # Dubbelklick - försök auto-flytta till foundation
        if ar_dubbelklick:
            if self._hantera_dubbelklick(mus_x, mus_y):
                return

        # Starta drag
        self.drag_drop.borja_drag(mus_x, mus_y)

    def _hantera_mussläpp(self, pos: Tuple[int, int]) -> None:
        """Hanterar när musknappen släpps"""
        if self.drag_drop.ar_aktiv():
            self.drag_drop.sluta_drag(pos[0], pos[1])

    def _hantera_tangent(self, key: int) -> None:
        """Hanterar tangenttryckningar"""
        if key == pygame.K_n:
            # Nytt spel
            self.spel.nytt_spel()
            self.drag_drop = DragDrop(self.spel)

        elif key == pygame.K_z or key == pygame.K_u:
            # Ångra (Z eller U)
            self.spel.angra()

        elif key == pygame.K_ESCAPE:
            # Avbryt pågående drag
            self.drag_drop.avbryt_drag()

    def _kolla_knappar(self, mus_x: int, mus_y: int) -> bool:
        """Kollar om en knapp klickades"""
        # Nytt spel
        nytt_spel_rect = self.renderer.hamta_nytt_spel_rect()
        if nytt_spel_rect.collidepoint(mus_x, mus_y):
            self.spel.nytt_spel()
            self.drag_drop = DragDrop(self.spel)
            return True

        # Ångra
        angra_rect = self.renderer.hamta_angra_rect()
        if angra_rect.collidepoint(mus_x, mus_y):
            self.spel.angra()
            return True

        return False

    def _hantera_dubbelklick(self, mus_x: int, mus_y: int) -> bool:
        """Hanterar dubbelklick - försöker flytta kort till foundation"""
        # Hitta kort under musen
        position = self._hitta_klickbart_kort(mus_x, mus_y)
        if not position:
            return False

        typ, stapel_index, _ = position

        # Hämta kortet
        if typ == "tableau":
            kolumn = self.spel.tableau[stapel_index]
            if kolumn.ar_tom():
                return False
            kort = kolumn.oversta_kort()
            if kort and kort.synlig:
                # Försök flytta till foundation
                if self.spel.auto_flytta_till_foundation(kort, typ, stapel_index):
                    kolumn.ta_bort_oversta()
                    kolumn.vand_oversta()
                    return True

        elif typ == "avlagg":
            kort = self.spel.stock.oversta_avlagg()
            if kort:
                if self.spel.auto_flytta_till_foundation(kort, typ, 0):
                    self.spel.stock.ta_fran_avlagg()
                    return True

        return False

    def _hitta_klickbart_kort(self, mus_x: int, mus_y: int) -> Optional[Tuple[str, int, int]]:
        """Hittar klickbart kort vid position"""
        # Kolla avlägg
        avlagg_rect = pygame.Rect(AVLAGG_X, AVLAGG_Y, KORT_BREDD, KORT_HOJD)
        if avlagg_rect.collidepoint(mus_x, mus_y):
            if not self.spel.stock.avlagg_tom():
                return ("avlagg", 0, 0)

        # Kolla tableau
        from ..utils.konstanter import TABLEAU_START_X, TABLEAU_START_Y, TABLEAU_MELLANRUM
        from ..utils.konstanter import KORT_OFFSET_SYNLIG, KORT_OFFSET_DOLT

        for i in range(7):
            kolumn = self.spel.tableau[i]
            if kolumn.ar_tom():
                continue

            x = TABLEAU_START_X + i * TABLEAU_MELLANRUM

            # Beräkna sista kortets y-position
            y = TABLEAU_START_Y
            for j, kort in enumerate(kolumn.kort[:-1]):
                if kort.synlig:
                    y += KORT_OFFSET_SYNLIG
                else:
                    y += KORT_OFFSET_DOLT

            rect = pygame.Rect(x, y, KORT_BREDD, KORT_HOJD)
            if rect.collidepoint(mus_x, mus_y):
                return ("tableau", i, len(kolumn.kort) - 1)

        return None

    def uppdatera(self) -> Tuple[Optional[list], Optional[Tuple[int, int]]]:
        """Uppdaterar och returnerar drag-info för rendering"""
        if self.drag_drop.ar_aktiv():
            mus_pos = pygame.mouse.get_pos()
            drag_pos = self.drag_drop.uppdatera_drag(mus_pos[0], mus_pos[1])
            drag_kort = self.drag_drop.hamta_drag_kort()
            return drag_kort, drag_pos
        return None, None
