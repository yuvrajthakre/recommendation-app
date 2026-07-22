import unittest

from recommender import build_rules, generate_recommendations


class RecommenderTests(unittest.TestCase):
    def test_build_rules_and_recommendations(self):
        transactions = [
            ["Laptop", "Mouse", "USB Cable"],
            ["Laptop", "Mouse"],
            ["Laptop", "Keyboard"],
            ["Mouse", "USB Cable"],
            ["Keyboard", "USB Cable"],
        ]

        rules = build_rules(transactions, min_support=0.2, min_confidence=0.5)
        self.assertTrue(rules)

        recommendations = generate_recommendations(["Laptop", "Mouse"], rules)
        self.assertTrue(any(item["item"] == "USB Cable" for item in recommendations))


if __name__ == "__main__":
    unittest.main()
