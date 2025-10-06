import argparse as ap
from pathlib import Path
import sys

from ndc.validate import validate_content
from ndc.util import check_text_is_safe


def main():
    arg_parser = ap.ArgumentParser()
    arg_parser.add_argument("file")
    args = arg_parser.parse_args()

    file_content = Path(args.file).read_text()
    is_valid, msg = validate_content(file_content)
    msg = ""
    if is_valid:
        print("The input deck is valid.")
    else:
        print("Validation failed. Error:")
        print(msg)
        sys.exit(1)


if __name__ == '__main__':
    main()
