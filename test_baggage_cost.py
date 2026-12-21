import unittest

from baggage_cost import compare


class TestCompare(unittest.TestCase):
    def test_upgrade_beats_extra_bags_and_sea_for_46kg(self):
        options = compare(extra_kg=46, extra_bag_price=1100,
                          upgrade_price=730, sea_freight_per_kg=25,
                          sea_freight_fixed=800)
        self.assertEqual(options[0].name, "Fare upgrade")
        self.assertEqual(options[0].total, 1460)

    def test_sea_wins_at_volume(self):
        options = compare(extra_kg=300, extra_bag_price=1100,
                          upgrade_price=730, sea_freight_per_kg=15,
                          sea_freight_fixed=800)
        self.assertEqual(options[0].name, "Sea freight")

    def test_partial_bag_rounds_up(self):
        options = compare(extra_kg=24, extra_bag_price=1100,
                          upgrade_price=730, sea_freight_per_kg=25)
        upgrade = [o for o in options if o.name == "Fare upgrade"][0]
        self.assertEqual(upgrade.total, 1460)

    def test_invalid_weight(self):
        with self.assertRaises(ValueError):
            compare(0, 1100, 730, 25)


if __name__ == "__main__":
    unittest.main()
