# Baggage Cost Comparator

搬家行李成本对比：多带行李时，买额外行李额、升舱位（多一件行李）、海运，哪个划算？

## Usage

No dependencies; Python 3.10+.

    python3 baggage_cost.py --extra-kg 46 --extra-bag-price 1100 \
        --upgrade-price 730 --sea-freight-per-kg 25 --sea-freight-fixed 800

    1. Fare upgrade: 1,460.00 CNY (upgrade 2 passenger(s), +23 kg each, arrives with you)
    2. Sea freight: 1,950.00 CNY (cheapest per kg at volume, but weeks slower)
    3. Extra checked bags: 2,200.00 CNY (2 bag(s) of 23 kg, arrives with you)

Rule of thumb the tool makes concrete: for 23-46 kg extra, upgrading
1-2 passengers usually beats both extra bags and sea freight; sea
freight only wins at larger volumes you do not need in the first month.

## Tests

    python3 -m unittest test_baggage_cost

## License

MIT
