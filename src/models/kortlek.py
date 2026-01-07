"""Kortlek för Klondike Patiens"""

import random
from typing import List, Optional
from .kort import Kort, Farg


class Kortlek:
    """En komplett kortlek med 52 kort"""

    def __init__(self):
        self.kort: List[Kort] = []
        self.skapa_komplett()

    def skapa_komplett(self) -> None:
        """Skapar en komplett kortlek med 52 kort"""
        self.kort = []
        for farg in Farg:
            for varde in range(1, 14):
                self.kort.append(Kort(farg=farg, varde=varde))

    def blanda(self) -> None:
        """Blandar kortleken"""
        random.shuffle(self.kort)

    def dra(self) -> Optional[Kort]:
        """Drar översta kortet från leken"""
        if self.kort:
            return self.kort.pop()
        return None

    def dra_flera(self, antal: int) -> List[Kort]:
        """Drar flera kort från leken"""
        dragna = []
        for _ in range(antal):
            kort = self.dra()
            if kort:
                dragna.append(kort)
        return dragna

    def ar_tom(self) -> bool:
        """Returnerar True om kortleken är tom"""
        return len(self.kort) == 0

    def antal_kort(self) -> int:
        """Returnerar antal kort kvar i leken"""
        return len(self.kort)

    def __repr__(self) -> str:
        return f"Kortlek({len(self.kort)} kort)"
