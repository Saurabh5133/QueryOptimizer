import sqlparse
from sqlparse.sql import IdentifierList, Identifier, Where, Comparison, Function, Parenthesis
from sqlparse.tokens import Keyword, DML
import math
import re


# from sqlparse.sql import Identifier, IdentifierList
# from sqlparse.tokens import Keyword

# -----------------------------
# Simulated Database Metadata
# -----------------------------
TABLE_STATS = {
    "users": {"rows": 100000, "indexes": ["id", "email"]},
    "orders": {"rows": 500000, "indexes": ["id", "user_id"]},
    "products": {"rows": 20000, "indexes": ["id", "category_id"]},
    "payments": {"rows": 300000, "indexes": ["order_id"]},
}


# -----------------------------
# Utility Functions
# -----------------------------
def _extract_identifiers(token):
    if isinstance(token, IdentifierList):
        for identifier in token.get_identifiers():
            yield identifier.get_real_name()
    elif isinstance(token, Identifier):
        yield token.get_real_name()


# def _extract_tables(parsed):
#     tables = []
#     from_seen = False

#     for token in parsed.tokens:
#         if token.ttype is Keyword and token.value.upper() == "FROM":
#             from_seen = True
#             continue

#         if from_seen:
#             if isinstance(token, IdentifierList):
#                 for identifier in token.get_identifiers():
#                     tables.append(identifier.get_real_name())
#             elif isinstance(token, Identifier):
#                 tables.append(token.get_real_name())
#             elif token.ttype is Keyword:
#                 break

#     return [t for t in tables if t]



# def _extract_tables(parsed):
#     """
#     Extract real table names from FROM and JOIN clauses using sqlparse.
#     Handles aliases and multiple joins.
#     """

#     tables = set()
#     from_seen = False

#     for token in parsed.tokens:

#         # Detect FROM keyword
#         if token.ttype is Keyword and token.value.upper() == "FROM":
#             from_seen = True
#             continue

#         # After FROM, capture identifiers until next major clause
#         if from_seen:

#             # Stop if we hit WHERE / GROUP BY / ORDER BY
#             if token.ttype is Keyword:
#                 break

#             # Handle multiple tables separated by commas
#             if isinstance(token, IdentifierList):
#                 for identifier in token.get_identifiers():
#                     real_name = identifier.get_real_name()
#                     if real_name:
#                         tables.add(real_name.lower())

#             # Handle single table
#             elif isinstance(token, Identifier):
#                 real_name = token.get_real_name()
#                 if real_name:
#                     tables.add(real_name.lower())

#         # Independently detect JOIN tokens anywhere
#         if token.ttype is Keyword and "JOIN" in token.value.upper():
#             # Next meaningful token should be table name
#             idx = parsed.token_index(token)
#             next_token = parsed.token_next(idx)

#             if next_token:
#                 next_token = next_token[1]

#                 if isinstance(next_token, Identifier):
#                     real_name = next_token.get_real_name()
#                     if real_name:
#                         tables.add(real_name.lower())

#     return list(tables)






# def _extract_tables(parsed):
#     """
#     Recursively extract table names from FROM and JOIN clauses.
#     Properly handles aliases and nested tokens.
#     """

#     tables = set()

#     def extract_from_token(token):
#         # If token is Identifier → table reference
#         if isinstance(token, Identifier):
#             real_name = token.get_real_name()
#             if real_name:
#                 tables.add(real_name.lower())

#         # If IdentifierList → multiple tables
#         elif isinstance(token, IdentifierList):
#             for identifier in token.get_identifiers():
#                 real_name = identifier.get_real_name()
#                 if real_name:
#                     tables.add(real_name.lower())

#         # Recursively process child tokens
#         if hasattr(token, "tokens"):
#             for sub_token in token.tokens:
#                 extract_from_token(sub_token)

#     for token in parsed.tokens:
#         # Only start collecting after FROM or JOIN keywords
#         if token.ttype is Keyword and (
#             token.value.upper() == "FROM"
#             or "JOIN" in token.value.upper()
#         ):
#             # Next token should contain table reference
#             idx = parsed.token_index(token)
#             next_token = parsed.token_next(idx)
#             if next_token:
#                 extract_from_token(next_token[1])

#     return list(tables)





def _extract_tables(parsed):
    """
    Extract unique table names from FROM and JOIN clauses.
    Avoids duplicates and ignores column references.
    """

    tables = set()

    tokens = list(parsed.tokens)

    for i, token in enumerate(tokens):

        # FROM clause
        if token.ttype is Keyword and token.value.upper() == "FROM":
            next_token = parsed.token_next(i)
            if next_token:
                next_token = next_token[1]

                if isinstance(next_token, Identifier):
                    real_name = next_token.get_real_name()
                    if real_name:
                        tables.add(real_name.lower())

                elif isinstance(next_token, IdentifierList):
                    for identifier in next_token.get_identifiers():
                        real_name = identifier.get_real_name()
                        if real_name:
                            tables.add(real_name.lower())

        # JOIN clause
        if token.ttype is Keyword and "JOIN" in token.value.upper():
            next_token = parsed.token_next(i)
            if next_token:
                next_token = next_token[1]

                if isinstance(next_token, Identifier):
                    real_name = next_token.get_real_name()
                    if real_name:
                        tables.add(real_name.lower())

    return list(tables)


def _count_joins(query):
    return len(re.findall(r"\bJOIN\b", query.upper()))


def _count_predicates(parsed):
    count = 0
    for token in parsed.tokens:
        if isinstance(token, Where):
            for sub in token.tokens:
                if isinstance(sub, Comparison):
                    count += 1
    return count


def _count_aggregations(parsed):
    agg_count = 0
    for token in parsed.tokens:
        if isinstance(token, Function):
            agg_count += 1
    return agg_count


def _has_group_by(query):
    return 1 if "GROUP BY" in query.upper() else 0


def _has_order_by(query):
    return 1 if "ORDER BY" in query.upper() else 0


def _has_distinct(query):
    return 1 if "DISTINCT" in query.upper() else 0


def _has_select_star(query):
    return 1 if re.search(r"SELECT\s+\*", query.upper()) else 0


def _count_selected_columns(parsed):
    select_seen = False
    count = 0

    for token in parsed.tokens:
        if token.ttype is DML and token.value.upper() == "SELECT":
            select_seen = True
            continue

        if select_seen:
            if isinstance(token, IdentifierList):
                count = len(list(token.get_identifiers()))
                break
            elif isinstance(token, Identifier):
                count = 1
                break
            elif token.ttype is Keyword:
                break

    return count


def _detect_subquery_depth(query):
    return query.upper().count("SELECT") - 1


def _estimate_selectivity(query, tables):
    selectivity = 1.0

    for table in tables:
        if table in TABLE_STATS:
            for col in TABLE_STATS[table]["indexes"]:
                if col in query:
                    selectivity *= 0.05

    if ">" in query or "<" in query:
        selectivity *= 0.3

    if "=" in query:
        selectivity *= 0.1

    return max(selectivity, 0.0001)


# def _estimate_cardinality(tables, selectivity):
#     base_rows = 1
#     for table in tables:
#         if table in TABLE_STATS:
#             base_rows *= TABLE_STATS[table]["rows"]
#         else:
#             base_rows *= 100000  # default fallback

#     estimated_rows = base_rows * selectivity
#     return base_rows, max(estimated_rows, 1)


def _estimate_cardinality(tables, selectivity):
    """
    Realistic join cardinality estimation.
    Avoids cartesian explosion.
    """

    if not tables:
        return 1000, 1000

    # Start with first table
    first_table = tables[0]
    base_rows = TABLE_STATS.get(first_table, {}).get("rows", 100000)

    estimated_rows = base_rows

    # Apply join selectivity for each additional table
    for table in tables[1:]:
        table_rows = TABLE_STATS.get(table, {}).get("rows", 100000)

        # Simulated join selectivity (small reduction factor)
        join_selectivity = 0.05

        estimated_rows = estimated_rows * table_rows * join_selectivity

    # Apply predicate selectivity at the end
    estimated_rows = estimated_rows * selectivity

    # Cap minimum
    estimated_rows = max(estimated_rows, 1)

    return base_rows, estimated_rows


def _estimate_cost_features(num_joins, num_predicates, base_rows, est_rows, has_group_by, has_order_by):
    scan_cost = math.log(base_rows + 1)

    join_cost = (num_joins ** 1.3) * math.log(base_rows + 1)

    sort_cost = math.log(est_rows + 1) if has_order_by else 0

    group_cost = math.log(est_rows + 1) if has_group_by else 0

    total_cost_proxy = scan_cost + join_cost + sort_cost + group_cost

    return scan_cost, join_cost, sort_cost, group_cost, total_cost_proxy


# -----------------------------
# Main Feature Extractor
# -----------------------------
def extract_features(query: str) -> dict:
    parsed = sqlparse.parse(query)[0]

    tables = _extract_tables(parsed)
    num_tables = len(tables)
    num_joins = _count_joins(query)
    num_predicates = _count_predicates(parsed)
    num_aggregations = _count_aggregations(parsed)

    has_group_by = _has_group_by(query)
    has_order_by = _has_order_by(query)
    has_distinct = _has_distinct(query)
    select_star_flag = _has_select_star(query)

    num_selected_columns = _count_selected_columns(parsed)

    subquery_depth = _detect_subquery_depth(query)
    has_subquery = 1 if subquery_depth > 0 else 0

    selectivity = _estimate_selectivity(query, tables)
    base_rows, estimated_rows = _estimate_cardinality(tables, selectivity)

    scan_cost, join_cost, sort_cost, group_cost, total_cost_proxy = _estimate_cost_features(
        num_joins,
        num_predicates,
        base_rows,
        estimated_rows,
        has_group_by,
        has_order_by
    )

    index_usage_ratio = min(selectivity * 10, 1)

    return {
        "num_tables": num_tables,
        "num_joins": num_joins,
        "num_predicates": num_predicates,
        "num_aggregations": num_aggregations,
        "has_group_by": has_group_by,
        "has_order_by": has_order_by,
        "has_subquery": has_subquery,
        "subquery_depth": subquery_depth,
        "select_star_flag": select_star_flag,
        "num_selected_columns": num_selected_columns,
        "has_distinct": has_distinct,
        "estimated_base_rows": base_rows,
        "estimated_output_rows": estimated_rows,
        "estimated_scan_cost": scan_cost,
        "estimated_join_cost": join_cost,
        "estimated_sort_cost": sort_cost,
        "estimated_group_cost": group_cost,
        "estimated_total_cost_proxy": total_cost_proxy,
        "index_usage_ratio": index_usage_ratio,
    }