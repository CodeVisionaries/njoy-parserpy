from .parser import Parser


def validate_content(content: str) -> tuple[bool, str]:
    try:
        sections = Parser().parse(content)
        if len(sections) > 0:
            return True, ""
        return False, "No modules found"
    except Exception as e:
        print("Validation failed. Error:")
        return False, str(e)
