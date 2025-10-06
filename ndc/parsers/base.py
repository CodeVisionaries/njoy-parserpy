from typing import Any, Callable

from ..util import split_line


class LineIter:
    def __init__(self, content: str, callback=None):
        self.lines = content.splitlines()
        self.callback = callback
        self.index = 0

    def __next__(self):
        while self.index < len(self.lines):
            line = self.lines[self.index]
            self.index += 1
            line = line.strip()

            # remove anything after the '/' in the line
            # BUG: this should ignore backslashes enclosed by single quotes
            line_end_index = line.find("/")
            line = line[:line_end_index] if line_end_index >= 0 else line

            if self.callback:
                self.callback(line)

            if not line:
                continue

            return line

        raise StopIteration

    def __iter__(self):
        return self


def parse_card(iterator: LineIter, func: Callable[[list], Any]) -> Any:
    line = next(iterator)
    raw = split_line(line)
    return func(raw)


class BaseParser:
    def __init__(self, callback=None):
        self.data = {}
        self.callback = callback

    def parse(self, content: str):
        self.data = {"content": content}
        return self.data
