from .base import BaseParser, LineIter, parse_card
from ..models.heatr import (
    HeatrCard1,
    HeatrCard2,
    HeatrCard3,
    HeatrCard4,
    HeatrCard5,
    HeatrCard5a,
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


def parse_card3(line_iter: LineIter, card2: HeatrCard2) -> HeatrCard3:
    # assumes all on the same line - is this valid?
    mtk = []
    if card2.npk > 0:
        line = next(line_iter)
        items = split_line(line)
        assert len(items) == card2.npk
        mtk = [int(x) for x in items]
    return HeatrCard3(mtk=mtk)


def parse_card4(line_iter: LineIter, card2: HeatrCard2) -> HeatrCard4:
    # assumes all on the same line - is this valid?
    mta = []
    if card2.nqa > 0:
        line = next(line_iter)
        items = split_line(line)
        assert len(items) == card2.nqa, f"Expected {card2.nqa}, got: {len(items)}"
        mta = [int(x) for x in items]
    return HeatrCard4(mta=mta)


def parse_card5(line_iter: LineIter, card2: HeatrCard2) -> HeatrCard5:
    # assumes all on the same line - is this valid?
    qa = []
    if card2.nqa > 0:
        line = next(line_iter)
        items = split_line(line)
        assert len(items) == card2.nqa, f"Expected {card2.nqa}, got: {len(items)}"
        qa = [float(x) for x in items]
    return HeatrCard5(qa=qa)


def parse_card5a(line_iter: LineIter, card2: HeatrCard2) -> HeatrCard5:
    # assumes all on the same line - is this valid?
    qbar = []
    if card2.nqa > 0:
        line = next(line_iter)
        items = split_line(line)
        assert len(items) == card2.nqa, f"Expected {card2.nqa}, got: {len(items)}"
        qbar = [float(x) for x in items]
    return HeatrCard5a(qbar=qbar)


class HeatrParser(BaseParser):

    def parse(self, content: str):
        line_iter = LineIter(content)
        cards = {
            "card1": parse_card(line_iter, _card1),
            "card2": parse_card(line_iter, _card2),
        }

        cards["card3"] = parse_card3(line_iter, cards["card2"])
        cards["card4"] = parse_card4(line_iter, cards["card2"])
        cards["card5"] = parse_card5(line_iter, cards["card2"])
        cards["card5a"] = parse_card5a(line_iter, cards["card2"])

        self.data = HeatrModel(**cards)
        return self.data.model_dump()
