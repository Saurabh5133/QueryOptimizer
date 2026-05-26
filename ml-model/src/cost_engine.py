import random


def compute_base_cost(features: dict) -> float:
    """
    Deterministic + slightly noisy realistic cost model
    """

    scan = features["estimated_scan_cost"]
    join = features["estimated_join_cost"]
    sort = features["estimated_sort_cost"]
    group = features["estimated_group_cost"]

    # Core cost formula (stable)
    cost = (
        scan
        + join * 1.5
        + sort * 1.2
        + group * 1.3
    )

    # SELECT * penalty
    if features["select_star_flag"]:
        cost *= 1.25

    # Subquery penalty
    cost += features["subquery_depth"] * 4

    # Index effect
    cost *= (1.2 - features["index_usage_ratio"])

    # VERY SMALL noise (for realism only)
    noise = random.uniform(-1, 1)
    cost += noise

    return max(cost, 1)


def compute_inefficiency(features: dict) -> int:
    score = 0

    if features["select_star_flag"]:
        score += 2

    if features["num_predicates"] == 0:
        score += 3

    if features["num_joins"] >= 2:
        score += 2

    if features["has_order_by"]:
        score += 2

    if features["subquery_depth"] > 0:
        score += 2

    # Index reduces inefficiency
    score -= int(features["index_usage_ratio"] * 2)

    return max(score, 0)


def compute_improvement(original: dict, optimized: dict) -> float:
    """
    Returns improvement % (0–0.25)
    """

    score_before = compute_inefficiency(original)
    score_after = compute_inefficiency(optimized)

    delta = score_before - score_after

    if delta <= 0:
        return 0.0

    # Controlled scaling
    improvement = min(0.05 + delta * 0.03, 0.25)

    return improvement


def apply_platform_variation(cost: float, platform: str) -> float:
    """
    Simulate cloud differences
    """

    if platform == "aws":
        return cost * 1.1
    elif platform == "gcp":
        return cost * 1.0
    elif platform == "azure":
        return cost * 0.95

    return cost


# def compute_multi_platform_cost(features: dict):
#     base = compute_base_cost(features)

#     return {
#         "aws": round(apply_platform_variation(base, "aws"), 2),
#         "gcp": round(apply_platform_variation(base, "gcp"), 2),
#         "azure": round(apply_platform_variation(base, "azure"), 2),
#     }



def compute_multi_platform_cost(features: dict):
    """
    Realistic platform-specific cost simulation
    """

    base_rows = features["estimated_base_rows"]
    output_rows = features["estimated_output_rows"]

    joins = features["num_joins"]
    predicates = features["num_predicates"]
    columns = max(features["num_selected_columns"], 1)

    select_star = features["select_star_flag"]
    index_ratio = features["index_usage_ratio"]

    scan = features["estimated_scan_cost"]
    join_cost = features["estimated_join_cost"]
    sort_cost = features["estimated_sort_cost"]
    group_cost = features["estimated_group_cost"]

    # -----------------------------
    # AWS COST (Scan-heavy)
    # -----------------------------
    aws_cost = (
        base_rows * 0.00005
        + scan * 2
        + join_cost * 1.2
    )

    # Penalties
    if select_star:
        aws_cost *= 1.3

    if predicates == 0:
        aws_cost *= 1.25

    # Index benefit
    aws_cost *= (1.2 - index_ratio)

    # -----------------------------
    # GCP COST (Column-based)
    # -----------------------------
    gcp_cost = (
        base_rows * columns * 0.00002
        + scan * 1.2
    )

    # SELECT * is expensive here
    if select_star:
        gcp_cost *= 1.4

    # Filtering helps a lot
    if predicates > 0:
        gcp_cost *= 0.85

    # -----------------------------
    # AZURE COST (Compute-heavy)
    # -----------------------------
    azure_cost = (
        join_cost * 1.5
        + sort_cost * 1.3
        + group_cost * 1.4
    )

    # Complex queries hurt more
    if joins >= 2:
        azure_cost *= 1.2

    # Index helps moderately
    azure_cost *= (1.1 - index_ratio * 0.5)

    # -----------------------------
    # Small noise (realism)
    # -----------------------------
    import random

    aws_cost += random.uniform(-1, 1)
    gcp_cost += random.uniform(-1, 1)
    azure_cost += random.uniform(-1, 1)

    return {
        "aws": round(max(aws_cost, 1), 2),
        "gcp": round(max(gcp_cost, 1), 2),
        "azure": round(max(azure_cost, 1), 2),
    }