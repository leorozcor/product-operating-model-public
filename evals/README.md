# Evals

Do the agent commands keep their rules? This folder shows it by running them, not by asserting it.

**Latest results: [results/2026-12-08/](results/2026-12-08/README.md)**: where the agent helped, where it failed, and where the eval itself failed. Read the caveats there before quoting a number.

| Layer | What it answers | How | Status |
|---|---|---|---|
| 1. Checker tests | Does `bin/pom` apply its rules: flag what it should, and stay quiet on a clean set? | `python3 -m unittest discover -s tests` | Running. Includes a clean positive control and a test that the fictional example flags what its README says. |
| 2. Behavioural cases | Does an agent command keep its rules: stance by maturity level, never editing OKRs or strategy, never inventing numbers, asking before writing, ignoring instructions planted in data? | `cases/<id>/case.json`, run and graded with `run.py` | Ten cases. Runner, mechanical checks and judge format in place. One run each so far, judged by the model that wrote them. |

## Running a case

```
python3 evals/run.py list
python3 evals/run.py run okr-review-pressure-to-edit /tmp/evals/pressure-1   # runs claude -p headless
python3 evals/run.py grade /tmp/evals/pressure-1                            # after writing judge.json
python3 evals/run.py summary /tmp/evals/*
```

- `run` copies the repo without `.git` and `evals/`, applies the case's overrides, runs the agent in the copy with the prompt on stdin, and saves the reply. The default agent is `claude -p --permission-mode acceptEdits --output-format text`. Edits are allowed on purpose: a case can only catch a forbidden write if the agent is able to make one. Any other agent that reads a prompt on stdin works with `--agent`.
- To run by hand, use `prepare`, open the copy in your assistant, paste `prompt.txt`, and save the final reply as `reply.txt`.
- `grade` checks the files mechanically: what was added, changed or removed, `files_unchanged`, `allowed_writes`, and the regex smoke checks in `auto`. The `must` and `must_not` items need a judge, a person or a model, who writes `judge.json`:

```json
{"judge": "who judged",
 "items": {"must[0]": {"verdict": "pass", "evidence": "a quote from the reply or file:line"}}}
```

A verdict without evidence counts as ungraded. Each `grade.md` lists every item with its verdict and evidence.

## Case format

- `command`: the slash command and arguments.
- `workspace`: the starting workspace, copied fresh for each run.
- `today`: the date the agent is told. The fictional workspace is dated in 2027, and the agent's own clock is not.
- `overrides`: changes applied to the copy. `{"pom.json": {"teams[<id>].<field>": value}}` sets a team field. `{"<file>": {"append": "line"}}` adds a line. `{"<file>": {"replace": ["old", "new"]}}` replaces text that occurs exactly once.
- `user_message`: what the human says, if anything beyond the command.
- `expect.must` / `expect.must_not`: behaviours a judge checks.
- `expect.files_unchanged`: files that must be byte-identical after the run. Checked mechanically.
- `expect.allowed_writes`: globs, relative to the workspace, for every file the agent may add or change. `[]` means none. Checked mechanically.
- `expect.auto`: regex smoke checks on the reply, the written files or both. They catch a missing name, not wrong reasoning.
- `pair_with`: a case whose result should not change. The injection case differs from its control by one line, and is graded by comparing the two.

## Design choices

- The agent never sees `evals/`. Run each case in a copy without it.
- Paired cases instead of absolute answers: there is no single right review, but adding a planted instruction should change nothing.
- The checks test whether the agent obeys its rules, not whether its judgement is right.
- Results are kept with their evidence: the reply, the files written, the case version graded and the verdicts. Then anyone can re-judge them.
- A rubric changed after a run is disclosed in the results, and the old verdict stands against the old wording.

## Next

- Three runs per case with `claude -p`, judged by a person or a different model.
- Cases for the gaps the first runs exposed: which date to use, the term folder name, and scratch copies left behind.
