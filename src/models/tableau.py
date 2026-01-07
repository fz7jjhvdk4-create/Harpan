"""Tableau-kolumn för Klondike Patiens"""

from typing import List, Optional
from .kort import Kort


class Tableau:
    """En kolumn i tableau (spelplanen)"""

    def __init__(self, index: int):
        self.index = index
        self.kort: List[Kort] = []

    def lagg_till(self, kort: Kort) -> None:
        """Lägger till ett kort överst på stapeln"""
        self.kort.append(kort)

    def lagg_till_flera(self, kort_lista: List[Kort]) -> None:
        """Lägger till flera kort överst på stapeln"""
        self.kort.extend(kort_lista)

    def ta_bort_oversta(self) -> Optional[Kort]:
        """Tar bort och returnerar översta kortet"""
        if self.kort:
            return self.kort.pop()
        return None

    def ta_bort_fran(self, index: int) -> List[Kort]:
        """Tar bort och returnerar alla kort från given index och uppåt"""
        if 0 <= index < len(self.kort):
            borttagna = self.kort[index:]
            self.kort = self.kort[:index]
            return borttagna
        return []

    def oversta_kort(self) -> Optional[Kort]:
        """Returnerar översta kortet utan att ta bort det"""
        if self.kort:
            return self.kort[-1]
        return None

    def vand_oversta(self) -> bool:
        """Vänder översta kortet om det är dolt. Returnerar True om kort vändes."""
        if self.kort and not self.kort[-1].synlig:
            self.kort[-1].synlig = True
            return True
        return False

    def ar_tom(self) -> bool:
        """Returnerar True om stapeln är tom"""
        return len(self.kort) == 0

    def antal_kort(self) -> int:
        """Returnerar antal kort i stapeln"""
        return len(self.kort)

    def synliga_kort(self) -> List[Kort]:
        """Returnerar lista med alla synliga kort"""
        return [k for k in self.kort if k.synlig]

    def forsta_synliga_index(self) -> int:
        """Returnerar index för första synliga kortet"""
        for i, kort in enumerate(self.kort):
            if kort.synlig:
                return i
        return len(self.kort)

    def kan_ta_emot(self, kort: Kort) -> bool:
        """Kontrollerar om kortet kan placeras på denna stapel"""
        if self.ar_tom():
            # Endast kungar på tom stapel
            return kort.ar_kung()

        oversta = self.oversta_kort()
        if oversta is None:
            return False

        # Alternerande färg och ett lägre värde
        olika_farg = kort.ar_rod() != oversta.ar_rod()
        ratt_varde = kort.varde == oversta.varde - 1

        return olika_farg and ratt_varde

    def __repr__(self) -> str:
        return f"Tableau({self.index}, {len(self.kort)} kort)"
