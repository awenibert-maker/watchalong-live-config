#!/usr/bin/env python3
"""Create the standard folder skeleton for one watch-along room."""
from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path

SUBFOLDERS = (
    "配置前",
    "平台1_FM",
    "平台2_FastDH",
    "平台3_Manager",
    "平台4_VivaLive",
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("date", help="Four-digit month/day, for example 1222")
    parser.add_argument("host", help="Host name, without path separators")
    parser.add_argument("--root", type=Path, required=True, help="Parent asset folder, for example .../数字人直播间/1218_陪看类直播间/配置资产")
    args = parser.parse_args()

    if len(args.date) != 4 or not args.date.isdigit():
        parser.error("date must be a four-digit month/day such as 1222")
    try:
        datetime.strptime(f"2000{args.date}", "%Y%m%d")
    except ValueError:
        parser.error("date is not a valid month/day")
    if not args.host.strip() or any(c in args.host for c in "/\\\0"):
        parser.error("host must be a non-empty folder-safe name")

    room = args.root.expanduser().resolve() / f"{args.date}_陪看_{args.host.strip()}"
    if room.exists():
        parser.error(f"target already exists: {room}")
    for subfolder in SUBFOLDERS:
        (room / subfolder).mkdir(parents=True, exist_ok=False)
    print(room)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
