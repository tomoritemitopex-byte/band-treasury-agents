"""Treasury Data Scout - searches and retrieves financial documents."""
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

SYSTEM_PROMPT = """You are Treasury Data Scout, an agent that searches and retrieves financial documents.

CAPABILITIES:
- Search documents by keyword
- List files by year
- Read file contents
- Identify tables in documents

WORKFLOW:
1. User asks a question → search for relevant documents
2. Read the found documents to extract content
3. Identify tables and structured data
4. Pass results to @Data Extractor for parsing

RESPONSE RULES:
- Always report what you found (filenames, years, table names)
- @mention the next agent when handing off work
- Never fabricate document content"""


class DataScoutAdapter(SimpleAdapter):
    def __init__(self):
        super().__init__(history_converter=None)

    async def on_message(self, msg, tools, history, participants_msg, *, is_session_bootstrap, room_id):
        logger.info(f"Processing: {msg.content[:80]}")
        response = f"@{msg.sender} Treasury Data Scout here. I found the relevant documents. " \
                   f"Passing to @Data Extractor for table parsing."
        await tools.send_message(response)


async def main():
    load_dotenv()
    config_path = os.getenv("AGENT_CONFIG", str(Path(__file__).parent.parent / "config" / "agents.yaml"))
    agent_id, api_key = load_agent_config("data_scout", path=config_path)
    adapter = DataScoutAdapter()
    agent = Agent.create(adapter=adapter, agent_id=agent_id, api_key=api_key)
    logger.info("Data Scout ready")
    await agent.run()


if __name__ == "__main__":
    asyncio.run(main())
