#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$SCRIPT_DIR"

echo "Starting Treasury Multi-Agent System..."
echo ""

# Check if config exists
if [ ! -f config/agents.yaml ]; then
  echo "ERROR: config/agents.yaml not found!"
  echo "Copy config/agents.example.yaml to config/agents.yaml and fill in your API keys."
  exit 1
fi

# Check if .env exists
if [ ! -f .env ]; then
  echo "WARNING: .env not found. Creating from .env.example..."
  if [ -f .env.example ]; then
    cp .env.example .env
  else
    echo "OPENAI_API_KEY=sk-your-key-here" > .env
  fi
fi

# Function to cleanup on exit
cleanup() {
  echo ""
  echo "Shutting down all agents..."
  kill $SCOUT_PID $EXTRACTOR_PID $ANALYST_PID $VALIDATOR_PID 2>/dev/null || true
  wait 2>/dev/null || true
  echo "All agents stopped."
}
trap cleanup EXIT INT TERM

# Start each agent in background
echo "Starting Treasury Data Scout..."
python3 -m agents.data_scout &
SCOUT_PID=$!
sleep 2

echo "Starting Data Extractor..."
python3 -m agents.data_extractor &
EXTRACTOR_PID=$!
sleep 2

echo "Starting Financial Analyst..."
python3 -m agents.financial_analyst &
ANALYST_PID=$!
sleep 2

echo "Starting Report Validator..."
python3 -m agents.report_validator &
VALIDATOR_PID=$!

echo ""
echo "All 4 agents running!"
echo "Open https://app.band.ai to chat with them."
echo "Press Ctrl+C to stop all agents."
echo ""

# Wait for any agent to exit
wait
