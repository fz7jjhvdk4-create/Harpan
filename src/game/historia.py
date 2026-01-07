"""Historia (undo) för Klondike Patiens"""

from dataclasses import dataclass
from typing import List, Optional, Tuple, Any
from enum import Enum


class DragTyp(Enum):
    """Typer av drag som kan göras"""
    FLYTTA_TILL_TABLEAU = "tableau"
    FLYTTA_TILL_FOUNDATION = "foundation"
    DRA_FRAN_STOCK = "stock_dra"
    ATERSTALL_STOCK = "stock_aterstall"
    TA_FRAN_AVLAGG = "avlagg"


@dataclass
class Drag:
    """Representerar ett drag som kan ångras"""
    typ: DragTyp
    fran_typ: str          # "tableau", "foundation", "avlagg"
    fran_index: int        # Index för källan
    till_typ: str          # "tableau", "foundation"
    till_index: int        # Index för destinationen
    kort_varden: List[Tuple[str, int]]  # Lista av (färg.value, värde) för kort som flyttades
    vandning: bool = False  # Om ett kort vändes efter flytten

    def __repr__(self) -> str:
        return f"Drag({self.typ.value}: {self.fran_typ}[{self.fran_index}] -> {self.till_typ}[{self.till_index}])"


class Historia:
    """Hanterar undo-funktionalitet"""

    def __init__(self, max_storlek: int = 100):
        self.stack: List[Drag] = []
        self.max_storlek = max_storlek

    def spara(self, drag: Drag) -> None:
        """Sparar ett drag i historiken"""
        self.stack.append(drag)
        # Begränsa storleken
        if len(self.stack) > self.max_storlek:
            self.stack = self.stack[-self.max_storlek:]

    def angra(self) -> Optional[Drag]:
        """Returnerar senaste draget för att ångra det"""
        if self.stack:
            return self.stack.pop()
        return None

    def kan_angra(self) -> bool:
        """Returnerar True om det finns drag att ångra"""
        return len(self.stack) > 0

    def rensa(self) -> None:
        """Rensar all historik"""
        self.stack.clear()

    def antal_drag(self) -> int:
        """Returnerar antal sparade drag"""
        return len(self.stack)

    def __repr__(self) -> str:
        return f"Historia({len(self.stack)} drag)"
