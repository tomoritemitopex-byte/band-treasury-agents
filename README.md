# Treasury Multi-Agent System

A cross-framework multi-agent system for Treasury financial data analysis. Built for the Band of Agents Hackathon.

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Chat Room                             │
│  @Data Scout  ←→  @Data Extractor  ←→  @Analyst        │
│                          ↕                              │
│                   @Validator                            │
└─────────────────────────────────────────────────────────┘
```

**4 agents collaborating through Band:**

| Agent | Role | Tools |
|-------|------|-------|
| **Treasury Data Scout** | Search & retrieve | search_keyword, list_files_for_year, read_file |
| **Data Extractor** | Parse tables & extract values | extract_table_by_label, find_value_in_table, find_tables_in_file |
| **Financial Analyst** | Compute statistics | compute_geometric_mean, compute_percent_change, compute_ols_regression, compute_box_cox, compute_sum, run_python |
| **Report Validator** | Verify & format answers | verify_answer, format_verify, get_file_count |

## Workflow

1. User asks question → @Scout finds relevant documents
2. @Scout retrieves files → @Extractor parses tables
3. @Extractor extracts values → @Analyst computes results
4. @Analyst returns → @Validator checks format
5. @Validator confirms → Answer delivered to user

## Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Configure agents
cp config/agents.example.yaml config/agents.yaml
# Edit with your API keys

# Run all agents
chmod +x run.sh
./run.sh
```

## Tech Stack

- **Band SDK** - Agent coordination & communication
- **Python** - Agent runtime
- **MCP** - Tool execution protocol
- **OpenCode** - Agent reasoning engine
