"""Drag-and-drop hantering för Klondike Patiens"""

import pygame
from typing import List, Optional, Tuple
from dataclasses import dataclass
from ..models.kort import Kort
from ..game.spelmotor import Spelmotor
from ..utils.konstanter import (
    KORT_BREDD, KORT_HOJD, KORT_OFFSET_SYNLIG, KORT_OFFSET_DOLT,
    TABLEAU_START_X, TABLEAU_START_Y, TABLEAU_MELLANRUM,
    FOUNDATION_START_X, FOUNDATION_START_Y, FOUNDATION_MELLANRUM,
    STOCK_X, STOCK_Y, AVLAGG_X, AVLAGG_Y
)


@dataclass
class DragState:
    """Tillstånd för pågående drag"""
    aktivt: bool = False
    kort_lista: List[Kort] = None
    ursprung_typ: str = ""         # "tableau", "avlagg", "foundation"
    ursprung_index: int = 0        # Stapelindex
    kort_start_index: int = 0      # Index för första kortet i sekvensen
    start_x: int = 0
    start_y: int = 0
    offset_x: int = 0
    offset_y: int = 0

    def __post_init__(self):
        if self.kort_lista is None:
            self.kort_lista = []


class DragDrop:
    """Hanterar drag-and-drop av kort"""

    def __init__(self, spel: Spelmotor):
        self.spel = spel
        self.state = DragState()

    def borja_drag(self, mus_x: int, mus_y: int) -> bool:
        """Startar ett drag om musen är över ett dragbart kort"""
        position = self._hitta_kort_vid(mus_x, mus_y)
        if not position:
            return False

        typ, stapel_index, kort_index = position

        # Kontrollera om kortet kan dras
        kort_lista = self.spel.hamta_kort_fran_position(typ, stapel_index, kort_index)
        if not kort_lista:
            return False

        # Beräkna offset från musposition till kortets övre vänstra hörn
        kort_rect = self._berakna_kort_rect(typ, stapel_index, kort_index)

        self.state = DragState(
            aktivt=True,
            kort_lista=kort_lista.copy(),
            ursprung_typ=typ,
            ursprung_index=stapel_index,
            kort_start_index=kort_index,
            start_x=kort_rect.x,
            start_y=kort_rect.y,
            offset_x=mus_x - kort_rect.x,
            offset_y=mus_y - kort_rect.y
        )

        # Ta bort korten från ursprungsplatsen
        self.spel.ta_bort_kort_fran_position(typ, stapel_index, kort_index)

        return True

    def uppdatera_drag(self, mus_x: int, mus_y: int) -> Tuple[int, int]:
        """Uppdaterar drag-positionen. Returnerar (x, y) för ritning."""
        if not self.state.aktivt:
            return (0, 0)

        x = mus_x - self.state.offset_x
        y = mus_y - self.state.offset_y
        return (x, y)

    def sluta_drag(self, mus_x: int, mus_y: int) -> bool:
        """Avslutar draget och placerar korten"""
        if not self.state.aktivt:
            return False

        # Hitta destination
        destination = self._hitta_destination(mus_x, mus_y)

        if destination:
            typ, index = destination
            framgang = False

            if typ == "tableau":
                framgang = self.spel.flytta_till_tableau(
                    self.state.kort_lista,
                    self.state.ursprung_typ,
                    self.state.ursprung_index,
                    index,
                    self.state.kort_start_index
                )
            elif typ == "foundation" and len(self.state.kort_lista) == 1:
                framgang = self.spel.flytta_till_foundation(
                    self.state.kort_lista[0],
                    self.state.ursprung_typ,
                    self.state.ursprung_index,
                    index
                )

            if framgang:
                self._avsluta_drag()
                return True

        # Flytten misslyckades - lägg tillbaka korten
        self._aterstall_kort()
        self._avsluta_drag()
        return False

    def avbryt_drag(self) -> None:
        """Avbryter pågående drag och återställer korten"""
        if self.state.aktivt:
            self._aterstall_kort()
            self._avsluta_drag()

    def ar_aktiv(self) -> bool:
        """Returnerar True om ett drag pågår"""
        return self.state.aktivt

    def hamta_drag_kort(self) -> List[Kort]:
        """Returnerar korten som dras"""
        return self.state.kort_lista if self.state.aktivt else []

    def _avsluta_drag(self) -> None:
        """Återställer drag-tillståndet"""
        self.state = DragState()

    def _aterstall_kort(self) -> None:
        """Lägger tillbaka kort till ursprungsplatsen"""
        if self.state.ursprung_typ == "tableau":
            self.spel.tableau[self.state.ursprung_index].lagg_till_flera(
                self.state.kort_lista
            )
        elif self.state.ursprung_typ == "avlagg":
            for kort in reversed(self.state.kort_lista):
                kort.synlig = True
                self.spel.stock.avlagg.append(kort)
        elif self.state.ursprung_typ == "foundation":
            for kort in self.state.kort_lista:
                self.spel.foundations[self.state.ursprung_index].lagg_till(kort)

    def _hitta_kort_vid(self, mus_x: int, mus_y: int) -> Optional[Tuple[str, int, int]]:
        """Hittar kort vid musposition. Returnerar (typ, stapel_index, kort_index)"""
        # Kolla avlägg först
        avlagg_rect = pygame.Rect(AVLAGG_X, AVLAGG_Y, KORT_BREDD, KORT_HOJD)
        if avlagg_rect.collidepoint(mus_x, mus_y):
            if not self.spel.stock.avlagg_tom():
                return ("avlagg", 0, 0)

        # Kolla foundations
        for i in range(4):
            x = FOUNDATION_START_X + i * FOUNDATION_MELLANRUM
            rect = pygame.Rect(x, FOUNDATION_START_Y, KORT_BREDD, KORT_HOJD)
            if rect.collidepoint(mus_x, mus_y):
                if not self.spel.foundations[i].ar_tom():
                    return ("foundation", i, 0)

        # Kolla tableau (nedifrån och upp för att hitta översta synliga kort)
        for i in range(7):
            kolumn = self.spel.tableau[i]
            if kolumn.ar_tom():
                continue

            x = TABLEAU_START_X + i * TABLEAU_MELLANRUM
            y = TABLEAU_START_Y

            # Beräkna positioner för alla kort
            kort_positioner = []
            current_y = y
            for j, kort in enumerate(kolumn.kort):
                kort_positioner.append((current_y, kort))
                if kort.synlig:
                    current_y += KORT_OFFSET_SYNLIG
                else:
                    current_y += KORT_OFFSET_DOLT

            # Gå igenom bakifrån (översta kortet först)
            for j in range(len(kolumn.kort) - 1, -1, -1):
                kort_y = kort_positioner[j][0]
                kort = kolumn.kort[j]

                # Skapa rektangel (sista kortet har full höjd)
                if j == len(kolumn.kort) - 1:
                    h = KORT_HOJD
                else:
                    h = KORT_OFFSET_SYNLIG if kort.synlig else KORT_OFFSET_DOLT

                rect = pygame.Rect(x, kort_y, KORT_BREDD, h)

                if rect.collidepoint(mus_x, mus_y):
                    if kort.synlig:
                        return ("tableau", i, j)
                    break  # Dolda kort blockerar

        return None

    def _hitta_destination(self, mus_x: int, mus_y: int) -> Optional[Tuple[str, int]]:
        """Hittar destination för släpp. Returnerar (typ, index)"""
        # Kolla foundations
        for i in range(4):
            x = FOUNDATION_START_X + i * FOUNDATION_MELLANRUM
            rect = pygame.Rect(x, FOUNDATION_START_Y, KORT_BREDD, KORT_HOJD)
            if rect.collidepoint(mus_x, mus_y):
                return ("foundation", i)

        # Kolla tableau
        for i in range(7):
            x = TABLEAU_START_X + i * TABLEAU_MELLANRUM
            kolumn = self.spel.tableau[i]

            # Beräkna sista kortets position
            if kolumn.ar_tom():
                y = TABLEAU_START_Y
                h = KORT_HOJD
            else:
                y = TABLEAU_START_Y
                for kort in kolumn.kort:
                    if kort.synlig:
                        y += KORT_OFFSET_SYNLIG
                    else:
                        y += KORT_OFFSET_DOLT
                # Sista kortets position + dess höjd
                y = y - (KORT_OFFSET_SYNLIG if kolumn.kort[-1].synlig else KORT_OFFSET_DOLT)
                h = KORT_HOJD + 50  # Extra höjd för att underlätta släpp

            rect = pygame.Rect(x, y, KORT_BREDD, h)
            if rect.collidepoint(mus_x, mus_y):
                return ("tableau", i)

        return None

    def _berakna_kort_rect(self, typ: str, stapel_index: int,
                           kort_index: int) -> pygame.Rect:
        """Beräknar rektangel för ett kort"""
        if typ == "tableau":
            x = TABLEAU_START_X + stapel_index * TABLEAU_MELLANRUM
            y = TABLEAU_START_Y
            kolumn = self.spel.tableau[stapel_index]
            for i in range(kort_index):
                if kolumn.kort[i].synlig:
                    y += KORT_OFFSET_SYNLIG
                else:
                    y += KORT_OFFSET_DOLT
            return pygame.Rect(x, y, KORT_BREDD, KORT_HOJD)

        elif typ == "avlagg":
            return pygame.Rect(AVLAGG_X, AVLAGG_Y, KORT_BREDD, KORT_HOJD)

        elif typ == "foundation":
            x = FOUNDATION_START_X + stapel_index * FOUNDATION_MELLANRUM
            return pygame.Rect(x, FOUNDATION_START_Y, KORT_BREDD, KORT_HOJD)

        return pygame.Rect(0, 0, KORT_BREDD, KORT_HOJD)
