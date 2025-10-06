from .base import BaseParser, LineIter, parse_card
from ..models.moder import ModerCard1, ModerCard2, ModerCard3, ModerModel
from ..util import split_line


def _card1(raw: list) -> ModerCard1:
    assert len(raw) == 2, f"{raw}"
    return ModerCard1(nin=int(raw[0]), nout=int(raw[1]))


def _card2(raw: list) -> ModerCard2:
    return ModerCard2(tapeid=" ".join(raw) if raw else None)


def _parse_card3(iterator: LineIter) -> ModerCard3:
    card3_raw = []
    for line in iterator:
        items = split_line(line)
        if items[0] == "0":
            break

        assert len(items) == 2, f"Got {items}, expected 2 items"
        tape_id = int(items[0])
        mat_id = int(items[1])
        card3_raw.append((tape_id, mat_id))
    return ModerCard3(items=card3_raw)


class ModerParser(BaseParser):

    def parse(self, content: str):
        """
        We must note the logic from the fortran in NJOY below:
          if (iabs(nin).ge.1.and.iabs(nin).le.19) loop=1
        that card2 and card3 should only be present when
          1 <= abs(nin) <= 19
        """

        line_iter = LineIter(content)
        card1 = parse_card(line_iter, _card1)
        card2 = None
        card3 = None
        if 1 <= abs(card1.nin) <= 19:
            card2 = parse_card(line_iter, _card2)
            card3 = _parse_card3(line_iter)

        self.data = ModerModel(card1=card1, card2=card2, card3=card3)
        return self.data.model_dump()
