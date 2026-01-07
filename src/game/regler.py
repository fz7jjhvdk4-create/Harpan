"""Klondike-regler"""

from typing import List
from ..models.kort import Kort
from ..models.tableau import Tableau
from ..models.foundation import Foundation


class Regler:
    """Regelkontroll för Klondike Patiens"""

    @staticmethod
    def kan_flytta_till_tableau(kort: Kort, destination: Tableau) -> bool:
        """Kontrollerar om ett kort kan flyttas till en tableau-kolumn"""
        return destination.kan_ta_emot(kort)

    @staticmethod
    def kan_flytta_sekvens_till_tableau(kort_lista: List[Kort], destination: Tableau) -> bool:
        """Kontrollerar om en sekvens av kort kan flyttas till en tableau-kolumn"""
        if not kort_lista:
            return False
        # Kontrollera att första kortet kan placeras
        return destination.kan_ta_emot(kort_lista[0])

    @staticmethod
    def kan_flytta_till_foundation(kort: Kort, destination: Foundation) -> bool:
        """Kontrollerar om ett kort kan flyttas till en foundation"""
        return destination.kan_ta_emot(kort)

    @staticmethod
    def ar_giltig_tableau_sekvens(kort_lista: List[Kort]) -> bool:
        """Kontrollerar om en lista kort är en giltig tableau-sekvens"""
        if not kort_lista:
            return True

        for i in range(len(kort_lista) - 1):
            nuvarande = kort_lista[i]
            nasta = kort_lista[i + 1]

            # Måste vara alternerande färger
            if nuvarande.ar_rod() == nasta.ar_rod():
                return False

            # Måste vara fallande värde
            if nuvarande.varde != nasta.varde + 1:
                return False

        return True

    @staticmethod
    def hitta_basta_foundation(kort: Kort, foundations: List[Foundation]) -> int:
        """Hittar bästa foundation för ett kort, returnerar -1 om ingen passar"""
        for i, foundation in enumerate(foundations):
            if foundation.kan_ta_emot(kort):
                return i
        return -1
