from .base import BaseParser, LineIter, parse_card
from ..models.reconr import (
    ReconrCard1,
    ReconrCard2,
    ReconrCard3,
    ReconrCard4,
    ReconrCard5,
    ReconrCard6,
    ReconrSubCard,
    ReconrModel,
)
from ..util import split_line, get_with_check


def _card1(raw: list) -> ReconrCard1:
    assert len(raw) == 2, f"{raw}"
    return ReconrCard1(nendf=int(raw[0]), npend=int(raw[1]))


def _card2(raw: list) -> ReconrCard2:
    return ReconrCard2(tlabel=" ".join(raw) if raw else None)


def _card3(raw: list) -> ReconrCard3:
    mat = int(raw[0])
    ncards = get_with_check(raw, 1, tcast=int, default=0)
    ngrid = get_with_check(raw, 2, tcast=int, default=0)
    return ReconrCard3(mat=mat, ncards=ncards, ngrid=ngrid)


def _card4(raw: list) -> ReconrCard4:
    err = float(raw[0])
    tempr = get_with_check(raw, 1, tcast=float, default=0.0)
    errmax = get_with_check(raw, 2, tcast=float, default=err * 10)
    errint = get_with_check(raw, 3, tcast=float, default=err / 20000)
    return ReconrCard4(err=err, tempr=tempr, errmax=errmax, errint=errint)


def _subcard(line_iter: LineIter) -> ReconrSubCard | None:
    card3 = parse_card(line_iter, _card3)
    # mat = 0 terminates the cards
    if card3.mat == 0:
        return None

    card4 = parse_card(line_iter, _card4)

    # cards 5 and 6 are multiline - one entry per line
    card5_list = []
    card6_list = []
    for i in range(card3.ncards):
        line = next(line_iter)
        card5_list.append(line)
    for i in range(card3.ngrid):
        line = next(line_iter)
        enode = [float(x) for x in split_line(line)]
        card6_list.append(enode)

    return ReconrSubCard(
        card3=card3,
        card4=card4,
        card5=ReconrCard5(cards=card5_list),
        card6=ReconrCard6(enode=card6_list),
    )


# because reconr can repeat cards 3,4,5 and 6
# we store this as a subcard and must parse appropriately
def _subcards(line_iter: LineIter) -> list[ReconrSubCard]:
    cards = []
    while line_iter:
        could_be_card = _subcard(line_iter)
        if could_be_card is None:
            break
        cards.append(could_be_card)

    return cards


class ReconrParser(BaseParser):

    def parse(self, content: str):
        line_iter = LineIter(content)
        cards = {
            "card1": lambda x: parse_card(x, _card1),
            "card2": lambda x: parse_card(x, _card2),
            "cards": _subcards,
        }
        for k, v in cards.items():
            cards[k] = v(line_iter)

        self.data = ReconrModel(**cards)
        return self.data.model_dump()
