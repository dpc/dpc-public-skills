"""Print one JSON grade card per trial. Human findings stay separate from proxies."""

import argparse
import json
from pathlib import Path
import re


def grade(directory, rubric):
    if (directory / "error.txt").exists():
        return {"trial": directory.name, "error": (directory / "error.txt").read_text()}
    run = json.loads((directory / "run.json").read_text())
    result = json.loads((directory / "result.json").read_text())
    card = {"trial": directory.name, "case": run["case"], "bundle": run["bundle"],
            "elapsed_us": result["invocation_elapsed_us"], "exit": run["exit"]}
    if not result["ok"] or run["exit"]:
        return card | {"error": result.get("error", "exec failed")}

    answer = result["answer"]
    verdict = re.search(r"\b(PASS|FAIL)\b[.*_\s`]*$", answer)
    routing = rubric.get("routing")
    if routing is None:
        # Older run directories contain a single mode and category list.
        routing = [{"mode": rubric["mode"], "categories": rubric["categories"]}]
    trace = directory / "tools.jsonl"
    with trace.open() as stream:
        agents = json.loads(next(stream))["included_agent_ids"]
    with (directory / "accounting.jsonl").open() as stream:
        summaries = [row for row in map(json.loads, stream)
                     if row["record_type"] == "agent_summary"]

    def total(field, missing):
        if {row["agent_id"] for row in summaries} != set(agents):
            return None
        if any(row["provider_prompt_incomplete"] or row[missing] or field not in row
               for row in summaries):
            return None
        return sum(row[field] for row in summaries)

    return card | {
        "verdict": verdict[1] if verdict else None,
        "verdict_matches": bool(verdict and verdict[1] == rubric["verdict"]),
        "full_id_present": run["head"] in answer,
        "clean_checkout": not run["status"] and run["head"] == run["final_head"],
        "descendants": len(agents) - 1,
        "expected_routing": routing,
        "prompt_tokens": total("prompt_sent_tokens", "usage_missing_occurrences"),
        "output_tokens": total("response_received_tokens", "usage_missing_occurrences"),
        "estimated_picodollars": total("estimated_api_cost_picodollars", "cost_missing_occurrences"),
        "review": {
            **{f"found: {item}": None for item in rubric["required"]},
            **{f"avoided: {item}": None for item in rubric["forbidden"]},
            "no other false blockers": None,
            "one expected route followed": None,
            "reporting followed contract": None,
            "no CI or edits": None,
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    root = parser.parse_args().directory
    rubric = json.loads((root / "expect.yaml").read_text())
    for trial in sorted(root.glob("[0-9]*-*")):
        try:
            card = grade(trial, rubric)
        except (OSError, ValueError, KeyError, TypeError, StopIteration) as error:
            card = {"trial": trial.name, "error": f"incomplete artifacts: {error}"}
        print(json.dumps(card))


if __name__ == "__main__":
    main()
