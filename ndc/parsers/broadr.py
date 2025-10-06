from typing import Callable, Any

from .base import BaseParser, LineIter
from ..models.broadr import (
    BroadrCard1,
    BroadrCard2,
    BroadrCard3,
    BroadrCard4,
    BroadrCard5,
    BroadrModel,
)
from ..util import split_line, get_with_check


def _parse_card(iterator: LineIter, func: Callable[[list], Any]) -> Any:
    card = None
    for line in iterator:
        raw = split_line(line)
        if card is None:
            card = func(raw)
            break
    return card


def _card1(raw: list) -> BroadrCard1:
    assert len(raw) == 3, f"{raw}"
    return BroadrCard1(nendf=int(raw[0]), nin=int(raw[1]), nout=int(raw[2]))


def _card2(raw: list) -> BroadrCard2:
    mat1 = int(raw[0])
    ntemp2 = get_with_check(raw, 1, tcast=int, default=1)
    istart = get_with_check(raw, 2, tcast=int, default=0)
    istrap = get_with_check(raw, 3, tcast=int, default=0)
    temp1 = get_with_check(raw, 4, tcast=float, default=0.0)
    return BroadrCard2(
        mat1=mat1, ntemp2=ntemp2, istart=istart, istrap=istrap, temp1=temp1
    )


def _card3(raw: list) -> BroadrCard3:
    errthn = float(raw[0])
    thnmax = get_with_check(raw, 1, tcast=float, default=0.0)
    errmax = get_with_check(raw, 2, tcast=float, default=errthn * 10)
    errint = get_with_check(raw, 3, tcast=float, default=errthn / 20000)
    return BroadrCard3(errthn=errthn, thnmax=thnmax, errmax=errmax, errint=errint)


def _card4(raw: list) -> BroadrCard4:
    temp2 = [float(x) for x in raw]
    return BroadrCard4(temp2=temp2)


def _card5(raw: list) -> BroadrCard5:
    assert len(raw) == 1, f"{raw}"
    return BroadrCard5(mat1=int(raw[0]))


class BroadrParser(BaseParser):

    def parse(self, content: str):
        line_iter = LineIter(content)
        cards = {
            "card1": _card1,
            "card2": _card2,
            "card3": _card3,
            "card4": _card4,
            "card5": _card5,
        }
        for k, v in cards.items():
            cards[k] = _parse_card(line_iter, v)

        assert (
            len(cards["card4"].temp2) == cards["card2"].ntemp2
        ), f"Got {len(cards['card4'].temp2)} temps in card4, but expected {cards['card2'].ntemp2} from card2"

        self.data = BroadrModel(**cards)
        return self.data.model_dump()
