"""Shared treasury data analysis tools for all agents."""
import math
import re
import statistics
from typing import Any


def compute_geometric_mean(values: list[float]) -> float:
    if not values or any(v <= 0 for v in values):
        raise ValueError("All values must be positive")
    log_sum = sum(math.log(v) for v in values)
    return math.exp(log_sum / len(values))


def compute_percent_change(old: float, new_: float) -> float:
    if old == 0:
        raise ValueError("Old value cannot be zero")
    return ((new_ - old) / abs(old)) * 100


def compute_ols_regression(
    x: list[float], y: list[float]
) -> dict[str, float]:
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("x and y must have equal length >= 2")
    n = len(x)
    x_mean = statistics.mean(x)
    y_mean = statistics.mean(y)
    num = sum((xi - x_mean) * (yi - y_mean) for xi, yi in zip(x, y))
    den = sum((xi - x_mean) ** 2 for xi in x)
    slope = num / den if den != 0 else 0.0
    intercept = y_mean - slope * x_mean
    y_pred = [slope * xi + intercept for xi in x]
    ss_res = sum((yi - ypi) ** 2 for yi, ypi in zip(y, y_pred))
    ss_tot = sum((yi - y_mean) ** 2 for yi in y)
    r_squared = 1 - (ss_res / ss_tot) if ss_tot != 0 else 0.0
    return {"slope": slope, "intercept": intercept, "r_squared": r_squared}


def compute_box_cox(data: list[float], lam: float) -> list[float]:
    result = []
    for v in data:
        if lam == 0:
            result.append(math.log(v))
        else:
            result.append((v ** lam - 1) / lam)
    return result


def compute_sum(values: list[float]) -> float:
    return sum(values)


def extract_table_by_label(text: str, label: str) -> str | None:
    lines = text.split("\n")
    in_table = False
    table_lines = []
    for i, line in enumerate(lines):
        if label.lower() in line.lower():
            in_table = True
        if in_table:
            table_lines.append(line)
            if i + 1 < len(lines) and lines[i + 1].strip() == "":
                break
    return "\n".join(table_lines) if table_lines else None


def find_value_in_table(text: str, row_label: str, col_label: str) -> str | None:
    lines = text.split("\n")
    header = None
    col_idx = -1
    for line in lines:
        if "|" in line:
            cells = [c.strip() for c in line.split("|")]
            if header is None:
                for j, c in enumerate(cells):
                    if col_label.lower() in c.lower():
                        col_idx = j
                if col_idx >= 0:
                    header = cells
            else:
                for c in cells:
                    if row_label.lower() in c.lower():
                        return cells[col_idx] if col_idx < len(cells) else None
    return None


def find_tables_in_file(text: str) -> list[dict[str, Any]]:
    tables = []
    lines = text.split("\n")
    current_table = []
    for line in lines:
        if "|" in line and line.count("|") >= 2:
            current_table.append(line)
        else:
            if len(current_table) >= 2:
                header = [c.strip() for c in current_table[0].split("|") if c.strip()]
                tables.append({
                    "header": header,
                    "rows": len(current_table) - 1,
                    "preview": current_table[:3],
                })
            current_table = []
    if len(current_table) >= 2:
        header = [c.strip() for c in current_table[0].split("|") if c.strip()]
        tables.append({
            "header": header,
            "rows": len(current_table) - 1,
            "preview": current_table[:3],
        })
    return tables


def verify_answer(answer: str, question: str) -> dict[str, Any]:
    issues = []
    lines = answer.strip().split("\n")
    if len(lines) > 1:
        issues.append("Multiple lines - should be single line")
    if len(answer) > 250:
        issues.append(f"Too long: {len(answer)} chars (max 250)")
    nums = re.findall(r"-?\d+\.?\d*", answer)
    bracket_open = answer.count("[") + answer.count("(") + answer.count("{")
    bracket_close = answer.count("]") + answer.count(")") + answer.count("}")
    if bracket_open != bracket_close:
        issues.append(f"Unbalanced brackets: {bracket_open} open vs {bracket_close} close")
    return {
        "valid": len(issues) == 0,
        "issues": issues,
        "num_count": len(nums),
        "numbers": [float(n) for n in nums] if nums else [],
    }


def format_verify(answer: str) -> dict[str, Any]:
    answer = answer.replace("\u2212", "-")
    has_prose = len(re.findall(r"[a-zA-Z]{3,}", answer)) > 3
    bracket_open = answer.count("[") + answer.count("(") + answer.count("{")
    bracket_close = answer.count("]") + answer.count(")") + answer.count("}")
    return {
        "has_prose": has_prose,
        "brackets_balanced": bracket_open == bracket_close,
        "is_single_line": answer.count("\n") == 0,
    }
