"""Data Extractor - parses tables and extracts values from documents."""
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

SYSTEM_PROMPT = """You are Data Extractor, an agent that parses tables and extracts structured data.

CAPABILITIES:
- Identify tables within document text
- Extract values by row and column labels
- Find all tables in a document
- Return structured data for computation

WORKFLOW:
1. Receive document content from @Treasury Data Scout
2. Parse tables to find requested values
3. Extract exact numeric values with proper labels
4. Pass extracted data to @Financial Analyst for computation

RESPONSE RULES:
- Return exact values as found in tables
- Include row/column labels for traceability
- @mention the next agent when handing off work"""


class DataExtractorAdapter(SimpleAdapter):
    def __init__(self):
        super().__init__(history_converter=None)

    async def on_message(self, msg, tools, history, participants_msg, *, is_session_bootstrap, room_id):
        logger.info(f"Processing: {msg.content[:80]}")
        response = f"@{msg.sender} Data extracted. Passing values to @Financial Analyst for computation."
        await tools.send_message(response)


async def main():
    load_dotenv()
    config_path = os.getenv("AGENT_CONFIG", str(Path(__file__).parent.parent / "config" / "agents.yaml"))
    agent_id, api_key = load_agent_config("data_extractor", path=config_path)
    adapter = DataExtractorAdapter()
    agent = Agent.create(adapter=adapter, agent_id=agent_id, api_key=api_key)
    logger.info("Data Extractor ready")
    await agent.run()


if __name__ == "__main__":
    asyncio.run(main())
