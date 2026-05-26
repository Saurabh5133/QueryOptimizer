import math
from src.feature_extractor import extract_features


def _build_scan_node(table_name, uses_index, base_rows):
    if uses_index:
        node_type = "Index Scan"
        cost = math.log(base_rows + 1)
    else:
        node_type = "Seq Scan"
        cost = math.log(base_rows + 1) * 1.5

    return {
        "node_type": node_type,
        "table": table_name,
        "cost": round(cost, 3),
        "children": []
    }


def _build_join_node(left_node, right_node, join_type, join_cost):
    return {
        "node_type": join_type,
        "cost": round(join_cost, 3),
        "children": [left_node, right_node]
    }


def _build_sort_node(child_node, sort_cost):
    return {
        "node_type": "Sort",
        "cost": round(sort_cost, 3),
        "children": [child_node]
    }


def _build_aggregate_node(child_node, group_cost):
    return {
        "node_type": "Aggregate",
        "cost": round(group_cost, 3),
        "children": [child_node]
    }


# def generate_execution_plan(query: str):

#     features = extract_features(query)

#     num_tables = features["num_tables"]
#     num_joins = features["num_joins"]
#     base_rows = features["estimated_base_rows"]
#     join_cost = features["estimated_join_cost"]
#     sort_cost = features["estimated_sort_cost"]
#     group_cost = features["estimated_group_cost"]
#     index_ratio = features["index_usage_ratio"]

#     # Simulate tables
#     tables = []
#     for i in range(num_tables):
#         table_name = f"table_{i+1}"
#         uses_index = index_ratio > 0.3
#         scan_node = _build_scan_node(table_name, uses_index, base_rows)
#         tables.append(scan_node)

#     # Build join tree if multiple tables
#     if num_tables > 1:
#         current_node = tables[0]

#         for i in range(1, len(tables)):
#             join_type = "Hash Join" if index_ratio < 0.5 else "Nested Loop"
#             current_node = _build_join_node(
#                 current_node,
#                 tables[i],
#                 join_type,
#                 join_cost
#             )
#     else:
#         current_node = tables[0]

#     # Add aggregation if needed
#     if group_cost > 0:
#         current_node = _build_aggregate_node(current_node, group_cost)

#     # Add sort if needed
#     if sort_cost > 0:
#         current_node = _build_sort_node(current_node, sort_cost)

#     # Final root
#     plan = {
#         "node_type": "Query Plan",
#         "cost": round(features["estimated_total_cost_proxy"], 3),
#         "children": [current_node]
#     }

#     return plan



from src.feature_extractor import extract_features


def generate_execution_plan(query: str):

    features = extract_features(query)

    tables = features.get("tables", None)

    # If feature extractor does not expose table list,
    # extract again locally
    if not tables:
        from sqlparse import parse
        from src.feature_extractor import _extract_tables
        parsed = parse(query)[0]
        tables = _extract_tables(parsed)

    base_rows = features["estimated_base_rows"]
    join_cost = features["estimated_join_cost"]
    sort_cost = features["estimated_sort_cost"]
    group_cost = features["estimated_group_cost"]
    index_ratio = features["index_usage_ratio"]

    # Build scan nodes using REAL table names
    scan_nodes = []
    for table in tables:
        uses_index = index_ratio > 0.3

        if uses_index:
            node_type = "Index Scan"
        else:
            node_type = "Seq Scan"

        scan_nodes.append({
            "node_type": node_type,
            "table": table,
            "cost": round(base_rows ** 0.1, 3),
            "children": []
        })

    # Build join tree
    if len(scan_nodes) > 1:
        current_node = scan_nodes[0]

        for i in range(1, len(scan_nodes)):
            join_type = "Hash Join" if index_ratio < 0.5 else "Nested Loop"

            current_node = {
                "node_type": join_type,
                "cost": round(join_cost, 3),
                "children": [current_node, scan_nodes[i]]
            }
    else:
        current_node = scan_nodes[0]

    # Add aggregation if needed
    if group_cost > 0:
        current_node = {
            "node_type": "Aggregate",
            "cost": round(group_cost, 3),
            "children": [current_node]
        }

    # Add sort if needed
    if sort_cost > 0:
        current_node = {
            "node_type": "Sort",
            "cost": round(sort_cost, 3),
            "children": [current_node]
        }

    return {
        "node_type": "Query Plan",
        "cost": round(features["estimated_total_cost_proxy"], 3),
        "children": [current_node]
    }