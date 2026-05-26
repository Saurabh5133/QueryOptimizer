# def remove_select_star(query):
#     if "SELECT *" in query.upper():
#         return query.replace("SELECT *", "SELECT id")
#     return query


# def apply_rule_based_optimization(query):
#     optimized = remove_select_star(query)
#     return optimized






import re


def _remove_select_star(query):
    if re.search(r"SELECT\s+\*", query, re.IGNORECASE):
        return re.sub(
            r"SELECT\s+\*",
            "SELECT id",
            query,
            flags=re.IGNORECASE
        )
    return query


def _remove_redundant_distinct(query):
    if "DISTINCT" in query.upper() and "GROUP BY" in query.upper():
        return query.replace("DISTINCT", "")
    return query


def _remove_where_true(query):
    return re.sub(r"WHERE\s+1\s*=\s*1", "", query, flags=re.IGNORECASE)


def _reorder_simple_predicates(query):
    if "WHERE" not in query.upper():
        return query

    parts = re.split(r"\bWHERE\b", query, flags=re.IGNORECASE)
    if len(parts) != 2:
        return query

    base, where_clause = parts
    predicates = where_clause.split("AND")
    predicates = sorted(predicates, key=lambda x: len(x))
    new_where = " AND ".join(predicates)

    return f"{base} WHERE {new_where}"


def _normalize_whitespace(query):
    return " ".join(query.split())


def apply_rule_based_optimization(query: str) -> str:

    optimized = query

    optimized = _remove_select_star(optimized)
    optimized = _remove_redundant_distinct(optimized)
    optimized = _remove_where_true(optimized)
    optimized = _reorder_simple_predicates(optimized)
    optimized = _normalize_whitespace(optimized)

    return optimized