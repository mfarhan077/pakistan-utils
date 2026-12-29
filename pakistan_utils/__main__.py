"""Check a sample value from the command line."""

import argparse
import json
from dataclasses import asdict

from . import parse_cnic, parse_iban, parse_mobile


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m pakistan_utils",
        description="Check a value and print its parsed details as JSON.",
    )
    commands = parser.add_subparsers(required=True)
    for name, parse, label in (
        ("cnic", parse_cnic, "CNIC number"),
        ("mobile", parse_mobile, "Pakistani mobile number"),
        ("iban", parse_iban, "Pakistani IBAN"),
    ):
        command = commands.add_parser(name, help=f"Check a {label}")
        command.add_argument("value", help=label)
        command.set_defaults(parse=parse)

    args = parser.parse_args(argv)
    try:
        details = args.parse(args.value)
    except ValueError:
        # Parser error messages include the input; avoid echoing it on failure.
        print(json.dumps({"valid": False}))
        return 1

    print(json.dumps({"valid": True, **asdict(details)}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
