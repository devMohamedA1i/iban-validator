"""CLI for fin-iban-validator."""

from __future__ import annotations

import argparse
import json

from . import __version__
from .core import validate_bic, validate_card, validate_iban


def build_parser():
    p = argparse.ArgumentParser(
        prog="fin-iban-validator", description="Validate IBANs, BICs, and payment cards."
    )
    sub = p.add_subparsers(dest="command", required=True)
    for name in ("iban", "bic", "card"):
        cmd = sub.add_parser(name)
        cmd.add_argument("value")
        cmd.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    validators = {"iban": validate_iban, "bic": validate_bic, "card": validate_card}
    result = validators[args.command](args.value)
    print(json.dumps(result, indent=2) if args.json else f"valid={result['valid']}")
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
