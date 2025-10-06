from .base import BaseParser, LineIter
from ..models.moder import ModerCard1, ModerCard2, ModerCard3, ModerModel
from ..util import split_line


def _parse_card1(iterator: LineIter) -> ModerCard1:
    card1 = None
    for line in iterator:
        raw = split_line(line)
        if card1 is None:
            assert len(raw) == 2, f"{raw}"
            card1 = ModerCard1(nin=int(raw[0]), nout=int(raw[1]))
            break
    return card1


def _parse_card2(iterator: LineIter) -> ModerCard2:
    card2 = None
    for line in iterator:
        raw = split_line(line)
        if card2 is None:
            raw = split_line(line)
            card2 = ModerCard2(tapeid=" ".join(raw) if raw else None)
            break
    return card2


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
        card1 = _parse_card1(line_iter)
        card2 = None
        card3 = None
        if 1 <= abs(card1.nin) <= 19:
            card2 = _parse_card2(line_iter)
            card3 = _parse_card3(line_iter)

        self.data = ModerModel(card1=card1, card2=card2, card3=card3)
        return self.data.model_dump()
