from typing import Callable, Any

from .base import BaseParser, LineIter
from ..models.unresr import (
    UnresrCard1,
    UnresrCard2,
    UnresrCard3,
    UnresrCard4,
    UnresrModel,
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


def _card1(raw: list) -> UnresrCard1:
    assert len(raw) == 3, f"{raw}"
    return UnresrCard1(nendf=int(raw[0]), nin=int(raw[1]), nout=int(raw[2]))


def _card2(raw: list) -> UnresrCard2:
    matd = int(raw[0])
    ntemp = get_with_check(raw, 1, tcast=int, default=1)
    nsigz = get_with_check(raw, 2, tcast=int, default=1)
    iprint = get_with_check(raw, 3, tcast=int, default=0)
    return UnresrCard2(matd=matd, ntemp=ntemp, nsigz=nsigz, iprint=iprint)


def _card3(raw: list) -> UnresrCard3:
    temp = [float(x) for x in raw]
    return UnresrCard3(temp=temp)


def _card4(raw: list) -> UnresrCard4:
    sigz = [float(x) for x in raw]
    return UnresrCard4(sigz=sigz)


class UnresrParser(BaseParser):

    def parse(self, content: str):
        line_iter = LineIter(content)
        cards = {
            "card1": _card1,
            "card2": _card2,
            "card3": _card3,
            "card4": _card4,
        }
        for k, v in cards.items():
            cards[k] = _parse_card(line_iter, v)

        assert (
            len(cards["card3"].temp) == cards["card2"].ntemp
        ), f"Got {len(cards['card3'].temp)} temps in card3, but expected {cards['card2'].ntemp} from card2"
        assert (
            len(cards["card4"].sigz) == cards["card2"].nsigz
        ), f"Got {len(cards['card4'].sigz)} temps in card4, but expected {cards['card2'].nsigz} from card2"

        self.data = UnresrModel(**cards)
        return self.data.model_dump()
