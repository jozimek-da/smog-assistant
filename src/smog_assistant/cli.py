"""Command line: `smog-assistant sources` lists the registry and what is still to do."""

from __future__ import annotations

import argparse

from smog_assistant.config import get_settings
from smog_assistant.sources import load_sources


def _sources() -> None:
    for s in load_sources(get_settings().sources_file):
        flag = "public " if s.publishable else "local  "
        print(f"[{s.status:10}] {flag} {s.licence:27} {s.id}")


def main() -> None:
    parser = argparse.ArgumentParser(prog="smog-assistant")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("sources", help="list documents in data/sources.yaml")
    args = parser.parse_args()
    if args.command == "sources":
        _sources()


if __name__ == "__main__":
    main()
