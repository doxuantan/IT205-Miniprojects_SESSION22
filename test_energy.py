import unittest


def calculate_energy_financials(devices):

    total_energy = 0

    for item in devices:
        total_energy += item["new_index"] - item["old_index"]

    total_money = total_energy * 3000

    discount = 0

    if total_energy >= 50000:
        discount = 3
        total_money = total_money * 0.97

    return total_energy, discount, total_money


class TestEnergy(unittest.TestCase):

    def test_case_1(self):

        devices = [
            {
                "old_index": 1000,
                "new_index": 2000
            }
        ]

        self.assertEqual(
            calculate_energy_financials(devices),
            (1000, 0, 3000000)
        )

    def test_case_2(self):

        devices = [
            {
                "old_index": 0,
                "new_index": 50000
            }
        ]

        self.assertEqual(
            calculate_energy_financials(devices),
            (50000, 3, 145500000)
        )

    def test_case_3(self):

        devices = []

        self.assertEqual(
            calculate_energy_financials(devices),
            (0, 0, 0)
        )


if __name__ == "__main__":
    unittest.main()