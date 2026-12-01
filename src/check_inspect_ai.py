"""Score each case with inspect_ai's built-in scorers, through the library's own code."""
import asyncio
import json
import sys

import inspect_ai
from inspect_ai.model import ChatMessageUser, ModelOutput
from inspect_ai.scorer import Target, includes, match
from inspect_ai.solver import TaskState

from cases import CASES, TARGET, verdict


def make_state(text: str) -> TaskState:
    state = TaskState(model="none/none", sample_id=1, epoch=1, input="q",
                      messages=[ChatMessageUser(content="q")])
    state.output = ModelOutput.from_content(model="none/none", content=text)
    return state


SCORERS = {
    "match(numeric=True)": match(numeric=True),
    "match()": match(),
    "match(location='any', numeric=True)": match(location="any", numeric=True),
    "includes()": includes(),
}


async def main() -> None:
    rows = []
    for text, ok in CASES:
        row = {"output": text}
        for name, scorer in SCORERS.items():
            score = await scorer(make_state(text), Target(TARGET))
            row[name] = verdict(score.value == "C", ok)
        rows.append(row)
    json.dump({"inspect_ai": inspect_ai.__version__, "target": TARGET, "rows": rows},
              sys.stdout, indent=2)


asyncio.run(main())
