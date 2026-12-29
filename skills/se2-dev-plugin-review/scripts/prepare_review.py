#!/usr/bin/env python3
"""Prepare a Pulsar Hub review from its PR URL."""

import argparse
from pathlib import Path

from _review_common import prepare


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pr_url", help="Pulsar Hub GitHub PR URL")
    parser.add_argument("--output", type=Path, help="Review artifact directory")
    args = parser.parse_args()
    return prepare(args.pr_url, args.output)


if __name__ == "__main__":
    raise SystemExit(main())
