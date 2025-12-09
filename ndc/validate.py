from .parser import Parser


def validate_content(content: str) -> tuple[bool, str]:
    try:
        sections = Parser().parse(content)
        if len(sections) > 0:
            return True, ""
        return False, "No modules found"
    except Exception as e:
        print(f"Validation failed. Error: {e}")
        return False, str(e)
