# llm/openrouter_llm.py

import json
import requests

from config import (
    OPENROUTER_API_KEY,
    MODEL,
    API_URL
)

# =====================================================
# OPENROUTER
# =====================================================

def ask_llm(query, context):

    prompt = f"""
You are a strict PDF retrieval assistant.

Answer ONLY from the PDF context.

If answer is unavailable,
say:
"I could not find that information in the PDFs."

==================================================
PDF CONTEXT
==================================================

{context}

==================================================
QUESTION
==================================================

{query}
"""

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.3,
        "max_tokens": 1200
    }

    headers = {
        "Authorization": (
            f"Bearer {OPENROUTER_API_KEY}"
        ),
        "Content-Type": "application/json"
    }

    response = requests.post(
        API_URL,
        headers=headers,
        data=json.dumps(payload),
        timeout=120
    )

    response.raise_for_status()

    result = response.json()

    content = result["choices"][0]["message"]["content"]

    # ---------------------------------------------
    # STRING
    # ---------------------------------------------

    if isinstance(content, str):
        return content

    # ---------------------------------------------
    # LIST FORMAT
    # ---------------------------------------------

    if isinstance(content, list):

        final_text = ""

        for item in content:

            if item.get("type") == "text":

                final_text += item.get(
                    "text",
                    ""
                )

        return final_text.strip()

    return str(content)