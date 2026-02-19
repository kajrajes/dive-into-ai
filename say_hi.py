#!/usr/bin/env python3

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Say hi to someone.")
    parser.add_argument(
        "name",
        nargs="?",
        help="Name to greet. If omitted, you'll be prompted.",
    )
    return parser


def say_hi(name: str | None) -> str:
    cleaned = (name or "").strip()
    if not cleaned:
        return "Hi!"
    return f"Hi, {cleaned}!"


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    name = args.name
    if name is None:
        try:
            name = input("What's your name? ").strip()
        except EOFError:
            name = ""

    print(say_hi(name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
