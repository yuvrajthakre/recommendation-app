from collections import Counter
from itertools import combinations


def _normalize_transactions(transactions):
    return [sorted(set(txn)) for txn in transactions if txn]


def build_rules(transactions, min_support=0.2, min_confidence=0.5):
    normalized = _normalize_transactions(transactions)
    if not normalized:
        return []

    itemset_counts = Counter()
    for txn in normalized:
        for size in range(1, len(txn) + 1):
            for combo in combinations(txn, size):
                itemset_counts[combo] += 1

    total_transactions = len(normalized)
    rules = []

    for itemset, count in itemset_counts.items():
        if len(itemset) < 2:
            continue
        support = count / total_transactions
        if support < min_support:
            continue

        for antecedent_size in range(1, len(itemset)):
            for antecedent in combinations(itemset, antecedent_size):
                consequent = tuple(item for item in itemset if item not in antecedent)
                if not consequent:
                    continue
                antecedent_count = itemset_counts[antecedent]
                confidence = count / antecedent_count if antecedent_count else 0
                if confidence >= min_confidence:
                    rules.append(
                        {
                            "antecedent": list(antecedent),
                            "consequent": list(consequent),
                            "support": round(support, 3),
                            "confidence": round(confidence, 3),
                        }
                    )

    return sorted(rules, key=lambda rule: (-rule["confidence"], -rule["support"]))


def generate_recommendations(basket, rules):
    basket_set = set(basket)
    scored = []
    for rule in rules:
        antecedent = set(rule["antecedent"])
        if antecedent.issubset(basket_set):
            for item in rule["consequent"]:
                if item not in basket_set:
                    scored.append(
                        {
                            "item": item,
                            "confidence": rule["confidence"],
                            "support": rule["support"],
                        }
                    )

    if not scored:
        return []

    best_by_item = {}
    for entry in scored:
        item = entry["item"]
        current = best_by_item.get(item)
        if current is None or (
            entry["confidence"], entry["support"]
        ) > (current["confidence"], current["support"]):
            best_by_item[item] = entry

    return sorted(
        best_by_item.values(),
        key=lambda entry: (-entry["confidence"], -entry["support"], entry["item"]),
    )
