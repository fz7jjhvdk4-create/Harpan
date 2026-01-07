"""Spelmotor för Klondike Patiens"""

from typing import List, Optional, Tuple
from ..models.kort import Kort, Farg
from ..models.kortlek import Kortlek
from ..models.tableau import Tableau
from ..models.foundation import Foundation
from ..models.stock import Stock
from .regler import Regler
from .historia import Historia, Drag, DragTyp


class Spelmotor:
    """Huvudklassen som koordinerar hela spelet"""

    def __init__(self):
        self.tableau: List[Tableau] = []
        self.foundations: List[Foundation] = []
        self.stock: Stock = Stock()
        self.historia: Historia = Historia()
        self.valt_kort: Optional[Tuple[str, int, int]] = None  # (typ, stapel_index, kort_index)
        self.vinst: bool = False

    def nytt_spel(self) -> None:
        """Startar ett nytt spel"""
        # Skapa staplar
        self.tableau = [Tableau(i) for i in range(7)]
        self.foundations = [Foundation(i) for i in range(4)]
        self.stock = Stock()
        self.historia.rensa()
        self.valt_kort = None
        self.vinst = False

        # Skapa och blanda kortlek
        kortlek = Kortlek()
        kortlek.blanda()

        # Dela ut kort till tableau
        self._dela_ut_kort(kortlek)

        # Resterande kort till stock
        while not kortlek.ar_tom():
            kort = kortlek.dra()
            if kort:
                self.stock.lagg_till(kort)

    def _dela_ut_kort(self, kortlek: Kortlek) -> None:
        """Delar ut kort till tableau enligt Klondike-regler"""
        for kolumn in range(7):
            for rad in range(kolumn + 1):
                kort = kortlek.dra()
                if kort:
                    # Endast översta kortet i varje kolumn är synligt
                    kort.synlig = (rad == kolumn)
                    self.tableau[kolumn].lagg_till(kort)

    def dra_fran_stock(self) -> bool:
        """Drar tre kort från stocken till avlägget"""
        if self.stock.stock_tom():
            # Återställ stocken om tom
            antal = self.stock.aterstall()
            if antal > 0:
                drag = Drag(
                    typ=DragTyp.ATERSTALL_STOCK,
                    fran_typ="avlagg",
                    fran_index=0,
                    till_typ="stock",
                    till_index=0,
                    kort_varden=[],
                    vandning=False
                )
                self.historia.spara(drag)
                return True
            return False
        else:
            # Dra tre kort
            kort_lista = self.stock.dra_tre_kort()
            if kort_lista:
                drag = Drag(
                    typ=DragTyp.DRA_FRAN_STOCK,
                    fran_typ="stock",
                    fran_index=0,
                    till_typ="avlagg",
                    till_index=0,
                    kort_varden=[(k.farg.value, k.varde) for k in kort_lista],
                    vandning=False
                )
                self.historia.spara(drag)
                return True
        return False

    def flytta_till_tableau(self, kort_lista: List[Kort], fran_typ: str,
                            fran_index: int, till_index: int,
                            kort_start_index: int = -1) -> bool:
        """Flyttar kort till en tableau-kolumn"""
        if not kort_lista:
            return False

        destination = self.tableau[till_index]

        # Kontrollera om flytten är giltig
        if not Regler.kan_flytta_sekvens_till_tableau(kort_lista, destination):
            return False

        # Utför flytten
        destination.lagg_till_flera(kort_lista)

        # Vänd eventuellt kort på källstapeln
        vandning = False
        if fran_typ == "tableau":
            vandning = self.tableau[fran_index].vand_oversta()

        # Spara för undo
        kort_varden = [(k.farg.value, k.varde) for k in kort_lista]
        drag = Drag(
            typ=DragTyp.FLYTTA_TILL_TABLEAU,
            fran_typ=fran_typ,
            fran_index=fran_index,
            till_typ="tableau",
            till_index=till_index,
            kort_varden=kort_varden,
            vandning=vandning
        )
        self.historia.spara(drag)

        return True

    def flytta_till_foundation(self, kort: Kort, fran_typ: str,
                                fran_index: int, till_index: int) -> bool:
        """Flyttar ett kort till en foundation"""
        destination = self.foundations[till_index]

        # Kontrollera om flytten är giltig
        if not Regler.kan_flytta_till_foundation(kort, destination):
            return False

        # Utför flytten
        destination.lagg_till(kort)

        # Vänd eventuellt kort på källstapeln
        vandning = False
        if fran_typ == "tableau":
            vandning = self.tableau[fran_index].vand_oversta()

        # Spara för undo
        drag = Drag(
            typ=DragTyp.FLYTTA_TILL_FOUNDATION,
            fran_typ=fran_typ,
            fran_index=fran_index,
            till_typ="foundation",
            till_index=till_index,
            kort_varden=[(kort.farg.value, kort.varde)],
            vandning=vandning
        )
        self.historia.spara(drag)

        # Kolla vinst
        self._kolla_vinst()

        return True

    def auto_flytta_till_foundation(self, kort: Kort, fran_typ: str, fran_index: int) -> bool:
        """Försöker automatiskt flytta ett kort till lämplig foundation"""
        foundation_index = Regler.hitta_basta_foundation(kort, self.foundations)
        if foundation_index >= 0:
            return self.flytta_till_foundation(kort, fran_typ, fran_index, foundation_index)
        return False

    def angra(self) -> bool:
        """Ångrar senaste draget"""
        drag = self.historia.angra()
        if not drag:
            return False

        if drag.typ == DragTyp.ATERSTALL_STOCK:
            # Återställ: flytta alla kort från stock tillbaka till avlägg
            while not self.stock.stock_tom():
                kort = self.stock.stock.pop()
                kort.synlig = True
                self.stock.avlagg.append(kort)

        elif drag.typ == DragTyp.DRA_FRAN_STOCK:
            # Flytta tillbaka kort från avlägg till stock (alla som drogs)
            antal_kort = len(drag.kort_varden)
            for _ in range(antal_kort):
                if not self.stock.avlagg_tom():
                    kort = self.stock.avlagg.pop()
                    kort.synlig = False
                    self.stock.stock.append(kort)

        elif drag.typ == DragTyp.FLYTTA_TILL_TABLEAU:
            # Flytta tillbaka kort
            destination = self.tableau[drag.till_index]
            antal = len(drag.kort_varden)
            kort_lista = destination.ta_bort_fran(len(destination.kort) - antal)

            # Återställ vändning
            if drag.vandning and drag.fran_typ == "tableau":
                oversta = self.tableau[drag.fran_index].oversta_kort()
                if oversta:
                    oversta.synlig = False

            # Lägg tillbaka korten
            if drag.fran_typ == "tableau":
                self.tableau[drag.fran_index].lagg_till_flera(kort_lista)
            elif drag.fran_typ == "avlagg":
                for kort in reversed(kort_lista):
                    kort.synlig = True
                    self.stock.avlagg.append(kort)

        elif drag.typ == DragTyp.FLYTTA_TILL_FOUNDATION:
            # Flytta tillbaka kort från foundation
            kort = self.foundations[drag.till_index].ta_bort_oversta()
            if kort:
                # Återställ vändning
                if drag.vandning and drag.fran_typ == "tableau":
                    oversta = self.tableau[drag.fran_index].oversta_kort()
                    if oversta:
                        oversta.synlig = False

                # Lägg tillbaka kortet
                if drag.fran_typ == "tableau":
                    self.tableau[drag.fran_index].lagg_till(kort)
                elif drag.fran_typ == "avlagg":
                    kort.synlig = True
                    self.stock.avlagg.append(kort)

        self.vinst = False
        return True

    def _kolla_vinst(self) -> None:
        """Kontrollerar om spelet är vunnet"""
        self.vinst = all(f.ar_komplett() for f in self.foundations)

    def ar_vunnet(self) -> bool:
        """Returnerar True om spelet är vunnet"""
        return self.vinst

    def kan_angra(self) -> bool:
        """Returnerar True om det finns drag att ångra"""
        return self.historia.kan_angra()

    def hamta_kort_fran_position(self, typ: str, stapel_index: int,
                                  kort_index: int) -> Optional[List[Kort]]:
        """Hämtar kort från en given position (för drag-and-drop)"""
        if typ == "tableau":
            if 0 <= stapel_index < 7:
                tableau = self.tableau[stapel_index]
                if 0 <= kort_index < len(tableau.kort):
                    kort = tableau.kort[kort_index]
                    if kort.synlig:
                        # Returnera alla kort från denna position och uppåt
                        return tableau.kort[kort_index:]
        elif typ == "avlagg":
            kort = self.stock.oversta_avlagg()
            if kort:
                return [kort]
        elif typ == "foundation":
            if 0 <= stapel_index < 4:
                kort = self.foundations[stapel_index].oversta_kort()
                if kort:
                    return [kort]
        return None

    def ta_bort_kort_fran_position(self, typ: str, stapel_index: int,
                                    kort_index: int) -> List[Kort]:
        """Tar bort och returnerar kort från en given position"""
        if typ == "tableau":
            if 0 <= stapel_index < 7:
                return self.tableau[stapel_index].ta_bort_fran(kort_index)
        elif typ == "avlagg":
            kort = self.stock.ta_fran_avlagg()
            if kort:
                return [kort]
        elif typ == "foundation":
            if 0 <= stapel_index < 4:
                kort = self.foundations[stapel_index].ta_bort_oversta()
                if kort:
                    return [kort]
        return []

    def __repr__(self) -> str:
        return f"Spelmotor(tableau={len(self.tableau)}, foundations={len(self.foundations)}, vinst={self.vinst})"
