import os
import re
import traceback
from openai import OpenAI

from src.validator import validate_query


# -----------------------------
# Configuration
# -----------------------------
MODEL_NAME = "gpt-4o-mini"
TIMEOUT_SECONDS = 10


def _mock_llm_rewrite(query: str) -> str:
    """
    Deterministic fallback rewrite.
    Used when API key is not available.
    """
    # Basic safe projection optimization
    if re.search(r"SELECT\s+\*", query, re.IGNORECASE):
        query = re.sub(
            r"SELECT\s+\*",
            "SELECT id",
            query,
            flags=re.IGNORECASE
        )

    return query


def _extract_sql_from_response(response_text: str) -> str:
    """
    Cleans markdown/code formatting from LLM output.
    """
    # Remove triple backticks
    response_text = re.sub(r"```sql", "", response_text, flags=re.IGNORECASE)
    response_text = re.sub(r"```", "", response_text)

    # Remove explanations if any
    lines = response_text.strip().split("\n")
    cleaned = " ".join(lines)

    return cleaned.strip()


def apply_llm_optimization(query: str) -> str:

    api_key = os.getenv("OPENAI_API_KEY")

    # -----------------------------
    # If No API Key → Use Mock
    # -----------------------------
    if not api_key:
        return _mock_llm_rewrite(query)

    # -----------------------------
    # Try Real LLM
    # -----------------------------
    try:
        client = OpenAI(api_key=api_key)

        prompt = f"""
You are a senior SQL query optimizer.

Rewrite the query to improve performance WITHOUT changing results.

STRICT RULES:
- Do NOT change tables or joins
- Do NOT change logic
- Do NOT remove filters
- Avoid SELECT *
- Push predicates earlier if possible
- Remove unnecessary ORDER BY
- Prefer indexed columns

IMPORTANT:
- If already optimized, return SAME query

Return ONLY SQL.

Query:
{query}
"""

        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a SQL optimization expert."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.1,
        )

        raw_output = response.choices[0].message.content
        optimized_query = _extract_sql_from_response(raw_output)

        # Validate before returning
        if validate_query(optimized_query):
            return optimized_query
        else:
            return _mock_llm_rewrite(query)

    except Exception:
        traceback.print_exc()
        return _mock_llm_rewrite(query)