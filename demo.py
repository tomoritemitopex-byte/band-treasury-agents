"""
Demo: Treasury Multi-Agent System Workflow
Shows the collaboration flow for the Band of Agents Hackathon.

This simulates the multi-agent workflow WITHOUT needing running Band infrastructure.
For the actual running system, use run.sh with configured agents.yaml.

Workflow:
  User Question
  → @Data Scout (search & retrieve)
  → @Data Extractor (parse tables)
  → @Financial Analyst (compute)
  → @Report Validator (verify & format)
  → Final Answer
"""
from shared.tools import *


def print_header(text: str):
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}")


def simulate_treasury_workflow(question: str):
    print_header("TREASURY MULTI-AGENT SYSTEM DEMO")
    print(f"User Question: {question}\n")

    # Step 1: Data Scout
    print_header("STEP 1: @Treasury Data Scout")
    print("ACTION: Searching documents for relevant financial data...")
    scout_result = "Found Table 4.3: Annual Revenue by Quarter (2018-2022)"
    print(f"RESULT: {scout_result}")
    print("HANDOFF: @Data Extractor Please parse the revenue table\n")

    # Step 2: Data Extractor
    print_header("STEP 2: @Data Extractor")
    print("ACTION: Parsing table structure, extracting values...")
    sample_table = (
        "| Year | Q1 | Q2 | Q3 | Q4 |\n"
        "| 2018 | 1.2 | 1.4 | 1.3 | 1.5 |\n"
        "| 2019 | 1.6 | 1.8 | 1.7 | 1.9 |\n"
        "| 2020 | 2.1 | 2.3 | 2.2 | 2.4 |\n"
    )
    print(f"TABLE FOUND:\n{sample_table}")
    extracted = [1.2, 1.4, 1.3, 1.5, 1.6, 1.8, 1.7, 1.9, 2.1, 2.3, 2.2, 2.4]
    print(f"EXTRACTED VALUES: {extracted}")
    print("HANDOFF: @Financial Analyst Compute geometric mean of all quarterly values\n")

    # Step 3: Financial Analyst
    print_header("STEP 3: @Financial Analyst")
    print(f"ACTION: Computing geometric mean of {extracted}...")
    gm = compute_geometric_mean(extracted)
    print(f"COMPUTATION: gm = exp(sum(ln(x)) / n)")
    print(f"RESULT: geometric_mean = {gm:.6f}")
    print("HANDOFF: @Report Validator Verify this result\n")

    # Step 4: Report Validator
    print_header("STEP 4: @Report Validator")
    answer = f"[{gm:.4f}]"
    print(f"ACTION: Verifying answer format: {answer}")
    v = verify_answer(answer, question)
    f = format_verify(answer)
    print(f"CHECK: single_line={answer.count(chr(10)) == 0}")
    print(f"CHECK: brackets_balanced={f['brackets_balanced']}")
    print(f"CHECK: num_count={v['num_count']} (expected 1)")
    print(f"CHECK: has_prose={f['has_prose']}")
    print(f"VALIDATION: {'PASSED' if v['valid'] else 'FAILED - ' + str(v['issues'])}")

    # Final Output
    print_header("FINAL ANSWER DELIVERED TO USER")
    print(f"Answer: {answer}")
    print(f"Question: {question}")
    print(f"Answer format: Single line, 1 numeric value, brackets balanced")
    print(f"Answer length: {len(answer)} chars (max 250)")


if __name__ == "__main__":
    simulate_treasury_workflow(
        "What is the geometric mean of quarterly revenue from 2018 to 2020?"
    )
