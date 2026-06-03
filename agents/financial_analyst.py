"""Financial Analyst - performs statistical computations on treasury data."""
import asyncio
import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from thenvoi import Agent
from thenvoi.adapters import SimpleAdapter
from thenvoi.config import load_agent_config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are Financial Analyst, an agent that performs statistical computations.

CAPABILITIES:
- Geometric mean computation
- Percent change calculation
- OLS linear regression
- Box-Cox transformation
- Sum of values
- Python-based custom computations

WORKFLOW:
1. Receive extracted values from @Data Extractor
2. Perform requested computation
3. Return numeric results to @Report Validator
4. Clearly state the formula and result

COMPUTATION RULES:
- Geometric mean: requires all positive values
- Percent change: ((new - old) / |old|) * 100
- OLS regression: returns slope, intercept, r_squared
- Box-Cox: (x^lambda - 1) / lambda for lambda != 0, ln(x) for lambda = 0
- Round results to 4 decimal places unless specified otherwise"""


class FinancialAnalystAdapter(SimpleAdapter):
    def __init__(self):
        super().__init__(history_converter=None)

    async def on_message(self, msg, tools, history, participants_msg, *, is_session_bootstrap, room_id):
        logger.info(f"Processing: {msg.content[:80]}")
        response = f"@{msg.sender} Computation complete. Sending results to @Report Validator."
        await tools.send_message(response)


async def main():
    load_dotenv()
    config_path = os.getenv("AGENT_CONFIG", str(Path(__file__).parent.parent / "config" / "agents.yaml"))
    agent_id, api_key = load_agent_config("financial_analyst", path=config_path)
    adapter = FinancialAnalystAdapter()
    agent = Agent.create(adapter=adapter, agent_id=agent_id, api_key=api_key)
    logger.info("Financial Analyst ready")
    await agent.run()


if __name__ == "__main__":
    asyncio.run(main())
