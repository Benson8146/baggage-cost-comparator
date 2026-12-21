#!/usr/bin/env python3
"""Compare ways to move extra luggage when relocating.

Options compared: buying extra checked bags, upgrading a fare class
for a bigger allowance, and shipping by sea freight.

Example:
    python3 baggage_cost.py --extra-kg 46 --extra-bag-price 1100 \
        --upgrade-price 730 --sea-freight-per-kg 25 --sea-freight-fixed 800
"""

from __future__ import annotations

import argparse
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Option:
    name: str
    total: float
    note: str


def compare(extra_kg: float, extra_bag_price: float, upgrade_price: float,
            sea_freight_per_kg: float, sea_freight_fixed: float = 0.0,
            bag_kg: float = 23.0) -> list[Option]:
    if extra_kg <= 0 or bag_kg <= 0:
        raise ValueError("weights must be positive")
    if min(extra_bag_price, upgrade_price, sea_freight_per_kg,
           sea_freight_fixed) < 0:
        raise ValueError("prices cannot be negative")
    bags = math.ceil(extra_kg / bag_kg)
    options = [
        Option("Extra checked bags", bags * extra_bag_price,
               f"{bags} bag(s) of {bag_kg:g} kg, arrives with you"),
        Option("Fare upgrade", bags * upgrade_price,
               f"upgrade {bags} passenger(s), +{bag_kg:g} kg each, "
               "arrives with you"),
        Option("Sea freight",
               sea_freight_fixed + extra_kg * sea_freight_per_kg,
               "cheapest per kg at volume, but weeks slower"),
    ]
    return sorted(options, key=lambda option: option.total)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Compare extra-bag, fare-upgrade and sea-freight costs.")
    parser.add_argument("--extra-kg", type=float, required=True)
    parser.add_argument("--extra-bag-price", type=float, required=True,
                        help="price of one extra checked bag")
    parser.add_argument("--upgrade-price", type=float, required=True,
                        help="fare upgrade price per passenger")
    parser.add_argument("--sea-freight-per-kg", type=float, required=True)
    parser.add_argument("--sea-freight-fixed", type=float, default=0.0)
    parser.add_argument("--bag-kg", type=float, default=23.0)
    parser.add_argument("--currency", default="CNY")
    args = parser.parse_args()
    options = compare(args.extra_kg, args.extra_bag_price,
                      args.upgrade_price, args.sea_freight_per_kg,
                      args.sea_freight_fixed, args.bag_kg)
    for rank, option in enumerate(options, 1):
        print(f"{rank}. {option.name}: {option.total:,.2f} {args.currency} "
              f"({option.note})")


if __name__ == "__main__":
    main()
