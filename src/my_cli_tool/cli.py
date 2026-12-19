import argparse

from . import __version__


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="my-cli-tool",
        description="A generic command-line tool.",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    parser.add_argument(
        "name",
        nargs="?",
        help="optional name to greet",
    )
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    if args.name:
        print(f"Hello, {args.name}!")
    else:
        print("Hello from my-cli-tool!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
