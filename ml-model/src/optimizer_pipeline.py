# from src.feature_extractor import extract_features
# from src.cost_predictor import predict_all
# from src.rule_optimizer import apply_rule_based_optimization
# from src.llm_optimizer import apply_llm_optimization
# from src.validator import validate_query
# from src.execution_plan import generate_execution_plan
# from src.explanation import generate_explanation
# from src.complexity_analyzer import compute_complexity


# IMPROVEMENT_THRESHOLD_PERCENT = 2.0


# def optimize_query(query: str, use_llm: bool = False):

#     trace = []

#     # -----------------------------
#     # Step 1: Feature Extraction
#     # -----------------------------
#     original_features = extract_features(query)

#     complexity_score, complexity_level = compute_complexity(original_features)

#     trace.append({
#     "step": "complexity_analysis",
#     "complexity_score": complexity_score,
#     "complexity_level": complexity_level
#     })

#     trace.append({
#         "step": "feature_extraction",
#         "details": original_features
#     })

#     prediction = predict_all(original_features)

#     cost_before = prediction["estimated_cost"]
#     strategy = prediction["strategy"]
#     strategy_confidence = prediction["strategy_confidence"]

#     trace.append({
#         "step": "strategy_prediction",
#         "strategy": strategy,
#         "confidence": strategy_confidence,
#         "cost_estimate": cost_before
#     })

#     best_query = query
#     best_cost = cost_before
#     llm_used = False

#     # -----------------------------
#     # Step 2: Rule-Based Optimization
#     # -----------------------------
#     rule_query = apply_rule_based_optimization(query)
#     rule_features = extract_features(rule_query)
#     rule_prediction = predict_all(rule_features)
#     rule_cost = rule_prediction["estimated_cost"]

#     trace.append({
#         "step": "rule_based_optimization",
#         "original_cost": cost_before,
#         "rule_cost": rule_cost
#     })

#     if rule_cost < best_cost:
#         best_query = rule_query
#         best_cost = rule_cost

#     # -----------------------------
#     # Step 3: Optional LLM Optimization
#     # -----------------------------
#     if use_llm:

#         llm_query = apply_llm_optimization(query)

#         if llm_query and validate_query(llm_query):

#             llm_features = extract_features(llm_query)
#             llm_prediction = predict_all(llm_features)
#             llm_cost = llm_prediction["estimated_cost"]

#             improvement_percent = ((cost_before - llm_cost) / cost_before) * 100

#             accepted = (
#                 llm_cost < best_cost
#                 and improvement_percent > IMPROVEMENT_THRESHOLD_PERCENT
#             )

#             trace.append({
#                 "step": "llm_attempt",
#                 "llm_cost": llm_cost,
#                 "improvement_percent": improvement_percent,
#                 "accepted": accepted
#             })

#             if accepted:
#                 best_query = llm_query
#                 best_cost = llm_cost
#                 llm_used = True

#         else:
#             trace.append({
#                 "step": "llm_attempt",
#                 "accepted": False,
#                 "reason": "validation_failed_or_empty"
#             })

#     # -----------------------------
#     # Final Calculations
#     # -----------------------------
#     cost_after = best_cost

#     improvement_percent = (
#         ((cost_before - cost_after) / cost_before) * 100
#         if cost_before > 0 else 0
#     )

#     # -----------------------------
#     # Execution Plans
#     # -----------------------------
#     execution_plan_before = generate_execution_plan(query)
#     execution_plan_after = generate_execution_plan(best_query)

#     trace.append({
#         "step": "final_selection",
#         "final_cost": cost_after,
#         "improvement_percent": improvement_percent,
#         "llm_used": llm_used
#     })

#     # -----------------------------
#     # Explanation
#     # -----------------------------
#     explanation = generate_explanation(
#         original_query=query,
#         optimized_query=best_query,
#         cost_before=cost_before,
#         cost_after=cost_after,
#         strategy=strategy,
#         strategy_confidence=strategy_confidence,
#         llm_used=llm_used,
#     )

#     # -----------------------------
#     # Final Response
#     # -----------------------------
#     return {
#         "original_query": query,
#         "optimized_query": best_query,
#         "cost_before": float(cost_before),
#         "cost_after": float(cost_after),
#         "improvement_percent": float(improvement_percent),
#         "strategy": strategy,
#         "strategy_confidence": strategy_confidence,
#         "execution_plan_before": execution_plan_before,
#         "execution_plan_after": execution_plan_after,
#         "llm_used": llm_used,
#         "explanation": explanation,
#         "optimization_trace": trace,
#         "complexity_score": complexity_score,
#         "complexity_level": complexity_level,
#     }



# # Backward compatibility wrapper
# # def optimize_query_pipeline(query: str, use_llm: bool = False):
# #     return optimize_query(query, use_llm)



# # Backward compatibility wrapper
# def optimize_query_pipeline(*args, **kwargs):
#     """
#     Supports old app.py calling convention.
#     Extracts query and use_llm safely.
#     """
#     if len(args) > 0:
#         query = args[0]
#     else:
#         query = kwargs.get("query")

#     # use_llm might be second positional or kwarg
#     if len(args) > 1:
#         use_llm = args[1]
#     else:
#         use_llm = kwargs.get("use_llm", False)

#     return optimize_query(query, use_llm)








from src.cost_predictor import predict_strategy

from src.feature_extractor import extract_features
from src.rule_optimizer import apply_rule_based_optimization
from src.llm_optimizer import apply_llm_optimization
from src.validator import validate_query
from src.execution_plan import generate_execution_plan
from src.explanation import generate_explanation
from src.complexity_analyzer import compute_complexity
from src.cost_engine import (
    compute_multi_platform_cost,
    compute_improvement,
)


IMPROVEMENT_THRESHOLD = 0.02


def optimize_query(query: str, use_llm: bool = False):

    trace = []

    # -----------------------------
    # Step 1: Features
    # -----------------------------
    original_features = extract_features(query)

    strategy, strategy_confidence = predict_strategy(original_features)

    complexity_score, complexity_level = compute_complexity(original_features)

    trace.append({
        "step": "complexity_analysis",
        "score": complexity_score,
        "level": complexity_level
    })

    # -----------------------------
    # Step 2: Cost BEFORE
    # -----------------------------
    cost_before = compute_multi_platform_cost(original_features)

    trace.append({
        "step": "baseline_cost",
        "cost": cost_before
    })

    best_query = query
    best_features = original_features

    # -----------------------------
    # Step 3: Rule Optimization
    # -----------------------------
    rule_query = apply_rule_based_optimization(query)

    if validate_query(rule_query):

        rule_features = extract_features(rule_query)

        improvement = compute_improvement(original_features, rule_features)

        trace.append({
            "step": "rule_optimization",
            "improvement": improvement
        })

        if improvement > IMPROVEMENT_THRESHOLD:
            best_query = rule_query

            if best_query.strip().lower() == query.strip().lower():
                cost_after = cost_before

            best_features = rule_features

    # -----------------------------
    # Step 4: LLM Optimization
    # -----------------------------
    llm_used = False

    if use_llm:
        llm_query = apply_llm_optimization(query)

        if llm_query and validate_query(llm_query):

            llm_features = extract_features(llm_query)

            improvement = compute_improvement(original_features, llm_features)

            trace.append({
                "step": "llm_attempt",
                "improvement": improvement
            })

            if improvement > IMPROVEMENT_THRESHOLD:
                best_query = llm_query
                best_features = llm_features
                llm_used = True

    # -----------------------------
    # Step 5: Cost AFTER
    # -----------------------------
    cost_after = compute_multi_platform_cost(best_features)

    # -----------------------------
    # Step 6: Improvement %
    # -----------------------------
    improvement_percent = {}

    for key in cost_before:
        before = cost_before[key]
        after = cost_after[key]

        if before > 0:
            improvement_percent[key] = round(((before - after) / before) * 100, 2)
        else:
            improvement_percent[key] = 0

    # -----------------------------
    # Step 7: Plans
    # -----------------------------
    execution_plan_before = generate_execution_plan(query)
    execution_plan_after = generate_execution_plan(best_query)

    # -----------------------------
    # Step 8: Explanation
    # -----------------------------
    # explanation = generate_explanation(
    #     original_query=query,
    #     optimized_query=best_query,
    #     cost_before=sum(cost_before.values()),
    #     cost_after=sum(cost_after.values()),
    #     strategy="hybrid_cost_based",
    #     strategy_confidence=0.9,
    #     llm_used=llm_used,
    # )




#     explanation = generate_explanation(
#     original_query=query,
#     optimized_query=best_query,
#     cost_before=sum(cost_before.values()),
#     cost_after=sum(cost_after.values()),
#     strategy="hybrid_cost_based",
#     strategy_confidence=0.9,
#     llm_used=llm_used,
#     original_features=original_features,
#     optimized_features=best_features
# )



    explanation = generate_explanation(
    original_query=query,
    optimized_query=best_query,
    cost_before=sum(cost_before.values()),
    cost_after=sum(cost_after.values()),
    strategy=strategy,
    strategy_confidence=strategy_confidence,
    llm_used=llm_used,
    original_features=original_features,
    optimized_features=best_features
)

    # -----------------------------
    # Final Response
    # -----------------------------
    return {
        "original_query": query,
        "optimized_query": best_query,

        "cost_before": cost_before,
        "cost_after": cost_after,
        "improvement_percent": improvement_percent,

        "execution_plan_before": execution_plan_before,
        "execution_plan_after": execution_plan_after,

        "complexity_score": complexity_score,
        "complexity_level": complexity_level,

        "strategy": strategy,
        "strategy_confidence": round(strategy_confidence, 2),

        "llm_used": llm_used,
        "explanation": explanation,
        "optimization_trace": trace
    }


def optimize_query_pipeline(*args, **kwargs):
    query = args[0] if args else kwargs.get("query")
    use_llm = args[1] if len(args) > 1 else kwargs.get("use_llm", False)

    return optimize_query(query, use_llm)