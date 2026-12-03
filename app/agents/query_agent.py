import json
import os

from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class QueryAgent:
    """Analyze biomedical questions and prepare literature search terms."""

    def __init__(self):
        api_key = os.getenv("GROQ_API_KEY")
        self.client = Groq(api_key=api_key) if api_key else None

    def analyze_query(self, query: str) -> dict:
        if not query or not query.strip():
            raise ValueError("Please enter a biomedical research question.")

        query = query.strip()

        if not self.client:
            return {
                "original_query": query,
                "disease": query,
                "research_goal": "Biomedical literature discovery",
                "keywords": [query],
                "message": "AI analysis is disabled. Add GROQ_API_KEY to .env.",
            }

        prompt = f"""
Analyze this biomedical research question:
{query}

Return ONLY valid JSON with:
- disease: disease or biological condition
- research_goal: main research objective
- keywords: 4 to 6 precise literature search terms

Focus on drug discovery, therapeutic targets, mechanisms,
biomarkers, and treatment research when relevant.
Do not invent scientific facts.

Example format:
{{
  "disease": "Alzheimer's disease",
  "research_goal": "Identify potential therapeutic targets",
  "keywords": [
    "Alzheimer's disease",
    "therapeutic targets",
    "amyloid beta",
    "tau protein"
  ]
}}
"""

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You analyze biomedical research questions. "
                        "Return valid JSON only."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            temperature=0.1,
        )

        content = response.choices[0].message.content or "{}"

        try:
            result = json.loads(content)
        except json.JSONDecodeError as exc:
            raise RuntimeError("AI returned invalid JSON.") from exc

        result["original_query"] = query
        result.setdefault("disease", query)
        result.setdefault("research_goal", "Biomedical literature discovery")
        result.setdefault("keywords", [query])

        return result