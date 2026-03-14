import json
import logging
from .planner_prompt import PLANNER_SYSTEM_PROMPT

logger = logging.getLogger("AURA_PLANNER")


class PlannerAgent:
    def __init__(self, llm_client):
        self.llm = llm_client

    def plan(self, user_task: str) -> list[str]:
        prompt = f"""
{PLANNER_SYSTEM_PROMPT}

User task:
{user_task}
"""

        raw_output = self.llm.generate(prompt)
        logger.info("PLANNER RAW OUTPUT:\n%s", raw_output)

        try:
            data = json.loads(raw_output)
            return data.get("steps", [])

        except Exception as e:
            logger.error("PLANNER PARSE FAILED: %s", e)

            # Safe fallback
            return [user_task]
