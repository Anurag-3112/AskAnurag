from typing import Callable


class QueryRewriter:
    def __init__(
        self,
        llm_call: Callable[[str], str]
    ):
        self.llm_call = llm_call

    def rewrite(self, query: str) -> str:
        prompt = f"""
Rewrite the user's question into a concise search query
for semantic retrieval over Anurag's project documentation.

Rules:
- Preserve the original meaning.
- Do not answer the question.
- Do not invent technologies, projects, or facts.
- Expand informal wording when useful.
- Return only the rewritten query.

User question:
{query}
""".strip()

        rewritten = self.llm_call(prompt).strip()

        if not rewritten:
            return query

        return rewritten