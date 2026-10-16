"""Score the skill descriptions against evals/triggers.jsonl.

A proxy for the harness's own skill choice: one `claude -p` call is shown every description in this
repo plus the plugin skills they pair with, and picks, for each prompt, the skills it would load.
Each case passes when every `expect` skill is picked and no `not` skill is; `ok` skills are
acceptable either way (a secondary skill that may or may not load).

Usage: python3 evals/run_triggers.py [--model haiku]
"""

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PLUGIN = {
    "tdd": "Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions red-green-refactor, or wants integration tests.",
    "diagnosing-bugs": "Diagnosis loop for hard bugs and performance regressions. Use when the user says diagnose/debug this, or reports something broken/throwing/failing/slow.",
    "code-review": "Review the changes since a fixed point along two axes: Standards and Spec.",
    "prototype": "Build a throwaway prototype to answer a design question.",
    "codebase-design": "Shared vocabulary for designing deep modules.",
}


def descriptions() -> dict[str, str]:
    found = {}
    for path in sorted(REPO.glob("*/*/SKILL.md")):
        if path.parts[-3] == "legacy":
            continue
        text = path.read_text()
        name = re.search(r"^name: (.+)$", text, re.M).group(1).strip()
        found[name] = re.search(r"^description: (.+)$", text, re.M).group(1).strip()
    return found


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="haiku")
    args = parser.parse_args()
    cases = [json.loads(line) for line in (REPO / "evals" / "triggers.jsonl").open()]
    skills = {**descriptions(), **PLUGIN}
    listing = "\n".join(f"- {name}: {text}" for name, text in skills.items())
    prompts = "\n".join(f"{i}. {c['prompt']}" for i, c in enumerate(cases))
    ask = (
        "You are an agent deciding which skills to load before answering a user message. "
        "These skills are available:\n" + listing + "\n\nFor each numbered user message below, list the "
        "skills you would load before starting (an empty list when none fits). Reply with only a JSON "
        'object mapping each number to a list of skill names, e.g. {"0": ["debugging"], "1": []}.\n\n' + prompts
    )
    done = subprocess.run(
        ["claude", "-p", "--model", args.model, "--output-format", "json"],
        input=ask, capture_output=True, text=True, check=True,
    )
    reply = json.loads(done.stdout)["result"]
    picks = json.loads(reply[reply.index("{"): reply.rindex("}") + 1])
    passed = 0
    for i, case in enumerate(cases):
        got = set(picks.get(str(i), []))
        missing = [s for s in case["expect"] if s not in got]
        wrong = [s for s in case["not"] if s in got]
        ok = not missing and not wrong
        passed += ok
        if not ok:
            print(f"FAIL {i}: {case['prompt'][:90]}\n  picked {sorted(got)}; missing {missing}; should not {wrong}")
    print(f"{passed}/{len(cases)} cases pass")
    return 0 if passed == len(cases) else 1


if __name__ == "__main__":
    sys.exit(main())
