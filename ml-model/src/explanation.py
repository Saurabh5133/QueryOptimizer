def _confidence_level(confidence):
    if confidence is None:
        return "unknown"

    if confidence > 0.85:
        return "high"
    elif confidence > 0.65:
        return "moderate"
    else:
        return "low"


def _strategy_reason(strategy):
    reasons = {
        "join_reordering": "Multiple joins detected. Reordering joins can significantly reduce intermediate result sizes.",
        "aggregation_pushdown": "Aggregation or sorting detected. Pushing aggregation closer to data source reduces processed rows.",
        "predicate_pushdown": "Filtering conditions detected. Applying predicates early reduces scan volume.",
        "projection_optimization": "Reducing selected columns lowers memory and I/O overhead."
    }

    return reasons.get(strategy, "Cost-based optimization applied.")


# def generate_explanation(
#     original_query,
#     optimized_query,
#     cost_before,
#     cost_after,
#     strategy,
#     strategy_confidence,
#     llm_used,
# ):

#     improvement = cost_before - cost_after
#     improvement_percent = (
#         (improvement / cost_before) * 100 if cost_before > 0 else 0
#     )

#     confidence_text = _confidence_level(strategy_confidence)
#     strategy_reason = _strategy_reason(strategy)

#     explanation_parts = []

#     explanation_parts.append(
#         f"The optimizer predicted '{strategy}' strategy with {confidence_text} confidence."
#     )

#     explanation_parts.append(strategy_reason)

#     explanation_parts.append(
#         f"Estimated cost reduced from {round(cost_before, 2)} to {round(cost_after, 2)} "
#         f"({round(improvement_percent, 2)}% improvement)."
#     )

#     if llm_used:
#         explanation_parts.append(
#             "An LLM-assisted rewrite was accepted after validating semantic correctness "
#             "and confirming cost improvement beyond threshold."
#         )
#     else:
#         explanation_parts.append(
#             "Rule-based optimization was sufficient, and LLM fallback was not required "
#             "or did not yield better improvement."
#         )

#     explanation_parts.append(
#         "Execution plans before and after optimization were analyzed to ensure reduced "
#         "operator cost and improved execution flow."
#     )

#     return " ".join(explanation_parts)



def generate_explanation(
    original_query,
    optimized_query,
    cost_before,
    cost_after,
    strategy,
    strategy_confidence,
    llm_used,
    original_features=None,
    optimized_features=None
):
    explanations = []

    # -----------------------------
    # Cost Summary
    # -----------------------------
    improvement = 0
    if cost_before > 0:
        improvement = ((cost_before - cost_after) / cost_before) * 100

    explanations.append(
        f"Estimated cost reduced from {round(cost_before,2)} to {round(cost_after,2)} "
        f"({round(improvement,2)}% improvement)."
    )

    # -----------------------------
    # Feature-based reasoning
    # -----------------------------
    if original_features and optimized_features:

        # SELECT *
        if original_features["select_star_flag"] and not optimized_features["select_star_flag"]:
            explanations.append("Projection optimization applied (SELECT * removed, fewer columns scanned).")

        # Predicate pushdown
        if optimized_features["num_predicates"] > original_features["num_predicates"]:
            explanations.append("Predicate pushdown applied (filters added earlier to reduce scanned rows).")

        # Join reduction
        if optimized_features["num_joins"] < original_features["num_joins"]:
            explanations.append("Join simplification applied (reduced join complexity).")

        # Index usage
        if optimized_features["index_usage_ratio"] > original_features["index_usage_ratio"]:
            explanations.append("Index utilization improved for faster data access.")

        # Sorting optimization
        if original_features["has_order_by"] and not optimized_features["has_order_by"]:
            explanations.append("Unnecessary ORDER BY removed to avoid sorting overhead.")

        # Subquery improvement
        if optimized_features["subquery_depth"] < original_features["subquery_depth"]:
            explanations.append("Subquery flattened or simplified for better execution.")

    # -----------------------------
    # Strategy Info
    # -----------------------------
    explanations.append(
        f"Optimization strategy: {strategy} (confidence {round(strategy_confidence*100)}%)."
    )

    if llm_used:
        explanations.append("AI-based rewriting contributed to optimization.")
    else:
        explanations.append("Rule-based optimization was sufficient.")

    # -----------------------------
    # No-change case (IMPORTANT)
    # -----------------------------
    if original_query.strip().lower() == optimized_query.strip().lower():
        explanations.append("Query was already near optimal; no significant structural changes were applied.")

    return " ".join(explanations)