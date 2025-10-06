import re


def split_line(line: str, sep=" ") -> list[str]:
    return [x.strip() for x in line.split(sep) if x]


def get_with_check(items: list, index: int, tcast=str, default=-1) -> str | float | int:
    if len(items) > index:
        return tcast(items[index])
    else:
        return default


def check_text_is_safe(text: str) -> bool:
    allowed_pattern = re.compile(r"^[a-zA-Z0-9_ \/,.-]*$")

    not_allowed_lines = []
    for line in text.split("\n"):
        if not allowed_pattern.match(line.strip()):
            not_allowed_lines.append(line.strip())

    print(not_allowed_lines)
    is_safe = len(not_allowed_lines) == 0
    return is_safe
