from .base import BaseParser
from ..models.moder import ModerCard1, ModerCard2, ModerCard3, ModerModel
from ..util import split_line


class ModerParser(BaseParser):

    def parse(self, content: str):
        """
        We must note the logic from the fortran in NJOY below:
          if (iabs(nin).ge.1.and.iabs(nin).le.19) loop=1
        that card2 and card3 should only be present when
          1 <= abs(nin) <= 19
        """
        card1 = None
        card2 = None
        card3 = None

        card3_raw = []

        for line in content.split("\n"):
            line = line.strip()

            # remove anything after the '/' in the line
            line_end_index = line.find("/")
            line = line[:line_end_index] if line_end_index >= 0 else line

            if self.callback:
                self.callback(line)

            if not line:
                continue

            raw = split_line(line)

            if card1 is None:
                assert len(raw) == 2, f"{raw}"
                card1 = ModerCard1(nin=int(raw[0]), nout=int(raw[1]))
            else:
                if 1 <= abs(card1.nin) <= 19:
                    if card2 is None:
                        raw = split_line(line)
                        card2 = ModerCard2(tapeid=" ".join(raw) if raw else None)
                    else:
                        items = split_line(line)
                        if items[0] == "0":  # Termination signal for card 3
                            break

                        assert len(items) == 2
                        tape_id = int(items[0])
                        mat_id = int(items[1])
                        card3_raw.append((tape_id, mat_id))

        card3 = ModerCard3(items=card3_raw)

        self.data = ModerModel(card1=card1, card2=card2, card3=card3)
        return self.data.model_dump()
