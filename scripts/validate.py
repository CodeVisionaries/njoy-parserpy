import argparse as ap
from pathlib import Path

from ndc.parser import njoy_parser


def main():
    arg_parser = ap.ArgumentParser()
    arg_parser.add_argument("file")
    args = arg_parser.parse_args()

    file_content = Path(args.file).read_text()
    try:
        njoy_parser.parse(file_content)
        print("The input deck is valid.")
    except Exception as e:
        print("Validation failed. Error:")
        print(e)


if __name__ == '__main__':
    main()
