import logging
from ..llm.ollama_client import OllamaClient

logger = logging.getLogger("AURA_VERIFIER")


class VerifierAgent:
    def __init__(self, llm_client: OllamaClient):
        self.llm = llm_client

    def verify_result(self, task: str, result: str) -> bool:
        """Verify if the result is appropriate for the task"""
        prompt = f"""
You are a verification agent. Check if the following result is relevant and accurate for the given task.

Task: {task}

Result: {result}

Respond with only "YES" if the result is good, or "NO" with a brief reason if not.
"""

        response = self.llm.generate(prompt).strip().upper()
        logger.info("VERIFICATION: %s", response)

        return response.startswith("YES")

    def verify_plan(self, plan: list[str]) -> bool:
        """Verify if the plan is logical"""
        plan_text = "\n".join(f"{i+1}. {step}" for i, step in enumerate(plan))

        prompt = f"""
Verify if this plan is logical and complete:

{plan_text}

Respond with "YES" if good, "NO" with reason if not.
"""

        response = self.llm.generate(prompt).strip().upper()
        return response.startswith("YES")
