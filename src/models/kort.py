"""Kort-klass för Klondike Patiens"""

from enum import Enum
from dataclasses import dataclass


class Farg(Enum):
    """Kortfärger"""
    HJARTAR = "hjärtar"
    RUTER = "ruter"
    SPADER = "spader"
    KLOVER = "klöver"

    def ar_rod(self) -> bool:
        """Returnerar True om färgen är röd (hjärtar eller ruter)"""
        return self in (Farg.HJARTAR, Farg.RUTER)

    def ar_svart(self) -> bool:
        """Returnerar True om färgen är svart (spader eller klöver)"""
        return self in (Farg.SPADER, Farg.KLOVER)


@dataclass
class Kort:
    """Representerar ett spelkort"""
    farg: Farg
    varde: int  # 1=Ess, 2-10, 11=Knekt, 12=Dam, 13=Kung
    synlig: bool = False

    def __post_init__(self):
        if not 1 <= self.varde <= 13:
            raise ValueError(f"Ogiltigt kortvärde: {self.varde}")

    def ar_rod(self) -> bool:
        """Returnerar True om kortet är rött"""
        return self.farg.ar_rod()

    def ar_svart(self) -> bool:
        """Returnerar True om kortet är svart"""
        return self.farg.ar_svart()

    def ar_ess(self) -> bool:
        """Returnerar True om kortet är ett ess"""
        return self.varde == 1

    def ar_kung(self) -> bool:
        """Returnerar True om kortet är en kung"""
        return self.varde == 13

    def ar_figur(self) -> bool:
        """Returnerar True om kortet är en figur (J, Q, K)"""
        return self.varde >= 11

    def vand(self) -> None:
        """Vänder kortet (byter synlighet)"""
        self.synlig = not self.synlig

    def varde_namn(self) -> str:
        """Returnerar kortets värde som sträng"""
        namn = {1: 'A', 11: 'J', 12: 'Q', 13: 'K'}
        return namn.get(self.varde, str(self.varde))

    def __repr__(self) -> str:
        symbol = {'hjärtar': '♥', 'ruter': '♦', 'spader': '♠', 'klöver': '♣'}
        s = symbol.get(self.farg.value, '?')
        v = self.varde_namn()
        synlig_str = "↑" if self.synlig else "↓"
        return f"{v}{s}{synlig_str}"

    def __eq__(self, other) -> bool:
        if not isinstance(other, Kort):
            return False
        return self.farg == other.farg and self.varde == other.varde

    def __hash__(self) -> int:
        return hash((self.farg, self.varde))
