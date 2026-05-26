# import pandas as pd
# import numpy as np
# import random

# def generate_dataset(n_samples=5000):

#     data = []

#     for _ in range(n_samples):

#         joins = np.random.randint(0, 6)
#         filters = np.random.randint(0, 8)
#         group_by = np.random.randint(0, 2)
#         order_by = np.random.randint(0, 2)
#         table_size = np.random.randint(1000, 1000000)
#         index_present = np.random.randint(0, 2)

#         # Cost formula (realistic logic)
#         base_cost = table_size * 0.0001
#         join_cost = joins * 50
#         filter_cost = filters * 10
#         group_cost = group_by * 40
#         order_cost = order_by * 30
#         index_bonus = -60 if index_present == 1 else 0

#         total_cost = (
#             base_cost
#             + join_cost
#             + filter_cost
#             + group_cost
#             + order_cost
#             + index_bonus
#         )

#         # Optimization strategy label
#         if joins >= 3:
#             strategy = "Use Join Reordering"
#         elif index_present == 0 and filters > 2:
#             strategy = "Add Index"
#         elif order_by == 1 and group_by == 0:
#             strategy = "Optimize Sorting"
#         else:
#             strategy = "No Major Optimization"

#         data.append([
#             joins,
#             filters,
#             group_by,
#             order_by,
#             table_size,
#             index_present,
#             total_cost,
#             strategy
#         ])

#     columns = [
#         "joins",
#         "filters",
#         "group_by",
#         "order_by",
#         "table_size",
#         "index_present",
#         "estimated_cost",
#         "strategy"
#     ]

#     return pd.DataFrame(data, columns=columns)




















# import random
# import pandas as pd


# def generate_dataset(n=5000):

#     data = []

#     for _ in range(n):

#         joins = random.randint(0, 4)
#         filters = random.randint(0, 3)
#         group_by = random.randint(0, 1)
#         order_by = random.randint(0, 1)
#         select_star = random.randint(0, 1)
#         table_size = random.randint(1000, 1000000)
#         index_present = random.randint(0, 1)

#         # ----------------------------
#         # Realistic Cost Formula
#         # ----------------------------

#         # Base scan cost (depends on table size)
#         base_cost = table_size * 0.0001

#         # Join cost grows exponentially
#         join_cost = joins * 50 * (1 + joins * 0.5)

#         # Filter cost
#         if index_present:
#             filter_cost = filters * 5
#         else:
#             filter_cost = filters * 25

#         # Group by cost
#         group_cost = group_by * 40

#         # Order by cost
#         order_cost = order_by * 35

#         # SELECT * penalty
#         # select_cost = select_star * 30
#         select_cost = select_star * (table_size * 0.0002)

#         estimated_cost = (
#             base_cost
#             + join_cost
#             + filter_cost
#             + group_cost
#             + order_cost
#             + select_cost
#         )

#         # Strategy classification
#         if joins >= 2:
#             strategy = "Use Join Reordering"
#         elif filters >= 2 and not index_present:
#             strategy = "Add Index"
#         elif select_star == 1:
#             strategy = "Avoid SELECT *"
#         else:
#             strategy = "No Major Optimization"

#         data.append([
#             joins,
#             filters,
#             group_by,
#             order_by,
#             select_star,
#             table_size,
#             index_present,
#             estimated_cost,
#             strategy
#         ])

#     columns = [
#         "joins",
#         "filters",
#         "group_by",
#         "order_by",
#         "select_star",
#         "table_size",
#         "index_present",
#         "estimated_cost",
#         "strategy"
#     ]

#     return pd.DataFrame(data, columns=columns)















# import random
# import pandas as pd


# def generate_dataset(n=5000):

#     data = []

#     for _ in range(n):

#         joins = random.randint(0, 4)
#         filters = random.randint(0, 3)
#         group_by = random.randint(0, 1)
#         order_by = random.randint(0, 1)
#         select_star = random.randint(0, 1)
#         table_size = random.randint(1000, 1000000)
#         index_present = random.randint(0, 1)

#         # ----------------------------
#         # Realistic Cost Formula
#         # ----------------------------

#         # Base scan cost (depends on table size)
#         base_cost = table_size * 0.0001

#         # Join cost grows exponentially
#         join_cost = joins * 50 * (1 + joins * 0.5)

#         # Filter cost
#         if index_present:
#             filter_cost = filters * 5
#         else:
#             filter_cost = filters * 25

#         # Group by cost
#         group_cost = group_by * 40

#         # Order by cost
#         order_cost = order_by * 35

#         # SELECT * penalty
#         # select_cost = select_star * 30
#         select_cost = select_star * (table_size * 0.0002)

#         estimated_cost = (
#             base_cost
#             + join_cost
#             + filter_cost
#             + group_cost
#             + order_cost
#             + select_cost
#         )

#         # Strategy classification
#         if joins >= 2:
#             strategy = "Use Join Reordering"
#         elif filters >= 2 and not index_present:
#             strategy = "Add Index"
#         elif select_star == 1:
#             strategy = "Avoid SELECT *"
#         else:
#             strategy = "No Major Optimization"

#         data.append([
#             joins,
#             filters,
#             group_by,
#             order_by,
#             select_star,
#             table_size,
#             index_present,
#             estimated_cost,
#             strategy
#         ])

#     columns = [
#         "joins",
#         "filters",
#         "group_by",
#         "order_by",
#         "select_star",
#         "table_size",
#         "index_present",
#         "estimated_cost",
#         "strategy"
#     ]

#     return pd.DataFrame(data, columns=columns)











# import random
# import math
# import pandas as pd
# from src.feature_extractor import extract_features


# TABLES = ["users", "orders", "products", "payments"]

# JOIN_TEMPLATES = [
#     "users JOIN orders ON users.id = orders.user_id",
#     "orders JOIN payments ON orders.id = payments.order_id",
#     "products JOIN orders ON products.id = orders.id"
# ]

# PREDICATES = [
#     "users.id = 10",
#     "orders.user_id = 50",
#     "products.category_id = 3",
#     "orders.amount > 100",
#     "users.age > 25"
# ]

# AGGREGATES = [
#     "COUNT(*)",
#     "SUM(orders.amount)",
#     "AVG(users.age)"
# ]


# def generate_random_query():
#     base_table = random.choice(TABLES)

#     query = f"SELECT id FROM {base_table}"

#     if random.random() < 0.6:
#         join_clause = random.choice(JOIN_TEMPLATES)
#         query = f"SELECT id FROM {join_clause}"

#     if random.random() < 0.7:
#         predicate = random.choice(PREDICATES)
#         query += f" WHERE {predicate}"

#     if random.random() < 0.4:
#         agg = random.choice(AGGREGATES)
#         query = f"SELECT {agg} FROM {base_table}"

#     if random.random() < 0.4:
#         query += " GROUP BY id"

#     if random.random() < 0.4:
#         query += " ORDER BY id"

#     return query


# def compute_synthetic_cost(features):
#     cost = 0

#     cost += features["estimated_scan_cost"]
#     cost += features["estimated_join_cost"] * 1.5
#     cost += features["estimated_sort_cost"] * 1.2
#     cost += features["estimated_group_cost"] * 1.3

#     # Penalize SELECT *
#     if features["select_star_flag"]:
#         cost *= 1.4

#     # Penalize deep subqueries
#     cost += features["subquery_depth"] * 5

#     # Penalize low index usage
#     cost *= (1.2 - features["index_usage_ratio"])

#     # Add small noise
#     noise = random.uniform(-2, 2)
#     cost += noise

#     return max(cost, 1)


# def classify_strategy(features):
#     if features["num_joins"] >= 2:
#         return "join_reordering"

#     if features["has_group_by"] or features["has_order_by"]:
#         return "aggregation_pushdown"

#     if features["num_predicates"] > 0:
#         return "predicate_pushdown"

#     return "projection_optimization"


# def generate_dataset(n_samples=1000):
#     data = []

#     for _ in range(n_samples):
#         query = generate_random_query()
#         features = extract_features(query)

#         cost = compute_synthetic_cost(features)
#         strategy = classify_strategy(features)

#         row = features.copy()
#         row["estimated_cost"] = cost
#         row["strategy"] = strategy

#         data.append(row)

#     return pd.DataFrame(data)


# if __name__ == "__main__":
#     df = generate_dataset(2000)
#     df.to_csv("../data/synthetic_dataset.csv", index=False)
#     print("Synthetic dataset generated successfully.")









import random
import math
import pandas as pd
import numpy as np

from src.feature_extractor import extract_features


TABLES = ["users", "orders", "products", "payments"]

JOIN_TEMPLATES = [
    "users JOIN orders ON users.id = orders.user_id",
    "orders JOIN payments ON orders.id = payments.order_id",
    "products JOIN orders ON products.id = orders.id"
]

PREDICATES = [
    "users.id = 10",
    "orders.user_id = 50",
    "products.category_id = 3",
    "orders.amount > 100",
    "users.age > 25"
]

AGGREGATES = [
    "COUNT(*)",
    "SUM(orders.amount)",
    "AVG(users.age)"
]


# -----------------------------
# Query Generator
# -----------------------------
def generate_random_query():
    base_table = random.choice(TABLES)

    query = f"SELECT id FROM {base_table}"

    # JOIN
    if random.random() < 0.6:
        join_clause = random.choice(JOIN_TEMPLATES)
        query = f"SELECT id FROM {join_clause}"

    # WHERE
    if random.random() < 0.7:
        predicate = random.choice(PREDICATES)
        query += f" WHERE {predicate}"

    # AGGREGATE
    if random.random() < 0.4:
        agg = random.choice(AGGREGATES)
        query = f"SELECT {agg} FROM {base_table}"

    # GROUP BY
    if random.random() < 0.4:
        query += " GROUP BY id"

    # ORDER BY
    if random.random() < 0.4:
        query += " ORDER BY id"

    return query


# -----------------------------
# Cost Function (More Realistic)
# -----------------------------
def compute_synthetic_cost(features):
    cost = 0

    # Base components
    cost += features["estimated_scan_cost"]
    cost += features["estimated_join_cost"] * random.uniform(1.2, 1.8)
    cost += features["estimated_sort_cost"] * random.uniform(1.0, 1.5)
    cost += features["estimated_group_cost"] * random.uniform(1.0, 1.4)

    # SELECT * penalty
    if features["select_star_flag"]:
        cost *= random.uniform(1.2, 1.6)

    # Subquery penalty
    cost += features["subquery_depth"] * random.uniform(3, 8)

    # Index effect
    cost *= (1.3 - features["index_usage_ratio"])

    # Add noise (important)
    noise = random.gauss(0, 3)
    cost += noise

    return max(cost, 1)


# -----------------------------
# Strategy Classification (Non-Deterministic)
# -----------------------------
def classify_strategy(features):
    joins = features["num_joins"]
    predicates = features["num_predicates"]
    has_group = features["has_group_by"]
    has_order = features["has_order_by"]

    # Probability-based decisions

    # Join-heavy queries
    if joins >= 2:
        if random.random() < 0.75:
            return "join_reordering"
        else:
            return random.choice([
                "predicate_pushdown",
                "aggregation_pushdown"
            ])

    # Aggregation / sorting
    if has_group or has_order:
        if random.random() < 0.7:
            return "aggregation_pushdown"
        else:
            return random.choice([
                "join_reordering",
                "projection_optimization"
            ])

    # Predicate-heavy
    if predicates > 0:
        if random.random() < 0.65:
            return "predicate_pushdown"
        else:
            return random.choice([
                "projection_optimization",
                "aggregation_pushdown"
            ])

    # Default case
    return random.choice([
        "projection_optimization",
        "predicate_pushdown"
    ])


# -----------------------------
# Feature Noise Injection
# -----------------------------
def add_feature_noise(features):
    noisy = features.copy()

    for key in noisy:
        if isinstance(noisy[key], (int, float)):
            noise = random.gauss(0, 0.05 * (abs(noisy[key]) + 1))
            noisy[key] = max(noisy[key] + noise, 0)

    return noisy


# -----------------------------
# Dataset Generator
# -----------------------------
def generate_dataset(n_samples=1000):
    data = []

    for _ in range(n_samples):
        query = generate_random_query()

        features = extract_features(query)

        # Add noise to features
        features_noisy = add_feature_noise(features)

        cost = compute_synthetic_cost(features_noisy)
        strategy = classify_strategy(features_noisy)

        row = features_noisy.copy()
        row["estimated_cost"] = cost
        row["strategy"] = strategy

        data.append(row)

    df = pd.DataFrame(data)

    return df


# -----------------------------
# Run Standalone
# -----------------------------
if __name__ == "__main__":
    df = generate_dataset(2000)
    df.to_csv("../data/synthetic_dataset.csv", index=False)
    print("Synthetic dataset generated successfully.")