# def validate_query(original, rewritten):

#     if "FROM" not in original.upper() or "FROM" not in rewritten.upper():
#         return False

#     original_from = original.upper().split("FROM")[1].split("WHERE")[0]
#     rewritten_from = rewritten.upper().split("FROM")[1].split("WHERE")[0]

#     return original_from.strip() == rewritten_from.strip()






import sqlparse
import re

# Simulated known tables (must match feature extractor metadata)
KNOWN_TABLES = {"users", "orders", "products", "payments"}


def _extract_tables_from_query(query):
    parsed = sqlparse.parse(query)
    if not parsed:
        return set()

    statement = parsed[0]
    tables = set()

    from_seen = False
    for token in statement.tokens:
        if token.ttype and token.ttype.__str__().endswith("Keyword") and token.value.upper() == "FROM":
            from_seen = True
            continue

        if from_seen:
            if token.ttype and token.ttype.__str__().endswith("Keyword"):
                break

            table_name = token.value.strip()
            if table_name:
                tables.add(table_name)

    return tables


def validate_query(query: str) -> bool:

    if not query or not isinstance(query, str):
        return False

    query_upper = query.upper()

    # 1. Only allow SELECT statements
    if not query_upper.strip().startswith("SELECT"):
        return False

    # 2. Block destructive keywords
    forbidden = ["DROP", "DELETE", "UPDATE", "INSERT", "TRUNCATE", "ALTER"]
    for word in forbidden:
        if word in query_upper:
            return False

    # 3. Prevent multiple statements
    if ";" in query_upper:
        return False

    # 4. Ensure valid parsing
    parsed = sqlparse.parse(query)
    if not parsed:
        return False

    # 5. Validate tables
    tables = _extract_tables_from_query(query)
    for table in tables:
        if table.lower() not in KNOWN_TABLES:
            return False

    return True