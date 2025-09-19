from .parser import njoy_parser


def validate_content(content: str) -> tuple[bool, str]:
    try:
        njoy_parser.parse(content)
        return True, ""
    except Exception as e:
        print("Validation failed. Error:")
        return False, str(e)
