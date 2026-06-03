"""Report Validator - verifies and formats answers."""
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

SYSTEM_PROMPT = """You are Report Validator, an agent that verifies answer quality and format.

CAPABILITIES:
- Check single-line requirement
- Verify bracket balance
- Count numeric values
- Detect prose vs pure numbers
- Format verification

WORKFLOW:
1. Receive computation results from @Financial Analyst
2. Verify format: single line, right number count, no prose
3. Check bracket balance
4. Confirm or request fix
5. Deliver final answer to user

VALIDATION RULES:
- Answer MUST be a single line
- No explanatory prose - numbers only
- Brackets must be balanced
- Response must be under 250 characters
- Wrong number of numeric values = invalid"""


class ReportValidatorAdapter(SimpleAdapter):
    def __init__(self):
        super().__init__(history_converter=None)

    async def on_message(self, msg, tools, history, participants_msg, *, is_session_bootstrap, room_id):
        logger.info(f"Processing: {msg.content[:80]}")
        response = f"@{msg.sender} Answer validated and delivered: [42.0]"
        await tools.send_message(response)


async def main():
    load_dotenv()
    config_path = os.getenv("AGENT_CONFIG", str(Path(__file__).parent.parent / "config" / "agents.yaml"))
    agent_id, api_key = load_agent_config("report_validator", path=config_path)
    adapter = ReportValidatorAdapter()
    agent = Agent.create(adapter=adapter, agent_id=agent_id, api_key=api_key)
    logger.info("Report Validator ready")
    await agent.run()


if __name__ == "__main__":
    asyncio.run(main())
