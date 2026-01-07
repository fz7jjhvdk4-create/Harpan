"""Foundation (grundstapel) för Klondike Patiens"""

from typing import List, Optional
from .kort import Kort, Farg


class Foundation:
    """En grundstapel (foundation) där kort byggs upp från ess till kung"""

    def __init__(self, index: int):
        self.index = index
        self.kort: List[Kort] = []
        self.farg: Optional[Farg] = None  # Sätts när första kortet läggs

    def lagg_till(self, kort: Kort) -> bool:
        """Lägger till ett kort på stapeln om det är tillåtet"""
        if self.kan_ta_emot(kort):
            if self.ar_tom():
                self.farg = kort.farg
            kort.synlig = True
            self.kort.append(kort)
            return True
        return False

    def ta_bort_oversta(self) -> Optional[Kort]:
        """Tar bort och returnerar översta kortet"""
        if self.kort:
            kort = self.kort.pop()
            if self.ar_tom():
                self.farg = None
            return kort
        return None

    def oversta_kort(self) -> Optional[Kort]:
        """Returnerar översta kortet utan att ta bort det"""
        if self.kort:
            return self.kort[-1]
        return None

    def kan_ta_emot(self, kort: Kort) -> bool:
        """Kontrollerar om kortet kan placeras på denna stapel"""
        if self.ar_tom():
            # Endast ess på tom stapel
            return kort.ar_ess()

        oversta = self.oversta_kort()
        if oversta is None:
            return False

        # Samma färg och nästa värde i ordningen
        samma_farg = kort.farg == self.farg
        ratt_varde = kort.varde == oversta.varde + 1

        return samma_farg and ratt_varde

    def ar_tom(self) -> bool:
        """Returnerar True om stapeln är tom"""
        return len(self.kort) == 0

    def ar_komplett(self) -> bool:
        """Returnerar True om stapeln är komplett (ess till kung)"""
        return len(self.kort) == 13

    def antal_kort(self) -> int:
        """Returnerar antal kort i stapeln"""
        return len(self.kort)

    def __repr__(self) -> str:
        farg_str = self.farg.value if self.farg else "tom"
        return f"Foundation({self.index}, {farg_str}, {len(self.kort)} kort)"
