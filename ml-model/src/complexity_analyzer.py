def compute_complexity(features: dict):
    """
    Compute query complexity score based on structural
    and semantic features.
    Returns (score, level)
    """

    score = 0

    # Structural complexity
    score += features.get("num_tables", 0) * 10
    score += features.get("num_joins", 0) * 15
    score += features.get("num_predicates", 0) * 5
    score += features.get("subquery_depth", 0) * 12
    score += features.get("num_aggregations", 0) * 8

    # Operation-based complexity
    if features.get("has_group_by"):
        score += 10
    if features.get("has_order_by"):
        score += 8
    if features.get("select_star_flag"):
        score += 5

    # Cardinality influence
    est_rows = features.get("estimated_output_rows", 0)

    if est_rows > 1_000_000:
        score += 15
    elif est_rows > 100_000:
        score += 10
    elif est_rows > 10_000:
        score += 5

    # Normalize to 0–100
    score = min(score, 100)

    # Determine level
    if score < 25:
        level = "Low"
    elif score < 50:
        level = "Medium"
    elif score < 75:
        level = "High"
    else:
        level = "Very High"

    return float(score), level