"""Stock (dragstapel) för Klondike Patiens"""

from typing import List, Optional
from .kort import Kort


class Stock:
    """Dragstapel och avlägg (waste pile)"""

    def __init__(self):
        self.stock: List[Kort] = []   # Dolda kort att dra från
        self.avlagg: List[Kort] = []  # Synliga kort som dragits

    def lagg_till(self, kort: Kort) -> None:
        """Lägger till ett kort i stocken"""
        kort.synlig = False
        self.stock.append(kort)

    def lagg_till_flera(self, kort_lista: List[Kort]) -> None:
        """Lägger till flera kort i stocken"""
        for kort in kort_lista:
            self.lagg_till(kort)

    def dra_kort(self) -> Optional[Kort]:
        """Drar ett kort från stocken till avlägget"""
        if self.stock:
            kort = self.stock.pop()
            kort.synlig = True
            self.avlagg.append(kort)
            return kort
        return None

    def dra_tre_kort(self) -> List[Kort]:
        """Drar upp till tre kort från stocken till avlägget"""
        dragna = []
        for _ in range(3):
            if self.stock:
                kort = self.stock.pop()
                kort.synlig = True
                self.avlagg.append(kort)
                dragna.append(kort)
        return dragna

    def ta_fran_avlagg(self) -> Optional[Kort]:
        """Tar översta kortet från avlägget"""
        if self.avlagg:
            return self.avlagg.pop()
        return None

    def aterstall(self) -> int:
        """Återställer alla kort från avlägget till stocken"""
        antal = len(self.avlagg)
        while self.avlagg:
            kort = self.avlagg.pop()
            kort.synlig = False
            self.stock.append(kort)
        return antal

    def oversta_avlagg(self) -> Optional[Kort]:
        """Returnerar översta kortet i avlägget utan att ta bort det"""
        if self.avlagg:
            return self.avlagg[-1]
        return None

    def stock_tom(self) -> bool:
        """Returnerar True om stocken är tom"""
        return len(self.stock) == 0

    def avlagg_tom(self) -> bool:
        """Returnerar True om avlägget är tomt"""
        return len(self.avlagg) == 0

    def antal_i_stock(self) -> int:
        """Returnerar antal kort i stocken"""
        return len(self.stock)

    def antal_i_avlagg(self) -> int:
        """Returnerar antal kort i avlägget"""
        return len(self.avlagg)

    def __repr__(self) -> str:
        return f"Stock(stock={len(self.stock)}, avlägg={len(self.avlagg)})"
