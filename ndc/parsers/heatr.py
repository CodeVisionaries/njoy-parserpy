from .base import BaseParser, LineIter, parse_card
from ..models.heatr import (
    HeatrCard1,
    HeatrCard2,
    HeatrModel,
)
from ..util import split_line, get_with_check


def _card1(raw: list) -> HeatrCard1:
    assert len(raw) > 2, f"{raw}"
    nplot = get_with_check(raw, 3, tcast=int, default=0)
    return HeatrCard1(nendf=int(raw[0]), nin=int(raw[1]), nout=int(raw[2]), nplot=nplot)


def _card2(raw: list) -> HeatrCard2:
    assert len(raw) > 0, f"{raw}"
    matd = int(raw[0])
    npk = get_with_check(raw, 1, tcast=int, default=0)
    nqa = get_with_check(raw, 2, tcast=int, default=0)
    ntemp = get_with_check(raw, 3, tcast=int, default=0)
    local = get_with_check(raw, 4, tcast=int, default=0)
    iprint = get_with_check(raw, 5, tcast=int, default=0)
    edbreak = get_with_check(raw, 6, tcast=float, default=0)
    return HeatrCard2(
        matd=matd,
        npk=npk,
        nqa=nqa,
        ntemp=ntemp,
        local=local,
        iprint=iprint,
        edbreak=edbreak,
    )


class HeatrParser(BaseParser):

    def parse(self, content: str):
        line_iter = LineIter(content)
        cards = {
            "card1": _card1,
            "card2": _card2,
        }
        for k, v in cards.items():
            cards[k] = parse_card(line_iter, v)

        self.data = HeatrModel(**cards)
        return self.data.model_dump()
