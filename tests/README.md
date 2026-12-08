# Testing the RAID skills

Run the standard-library suite from the repository root using Python 3.9 or newer.

```sh
python3 -B -m unittest discover -s tests
```

The tests compare each script's standard output against saved Markdown for two eval cases per skill. The trigger prompt lists document positive and negative skill selection examples. Live Claude Code runs used only synthetic JSON in temporary working folders.

| Skill | Prompt | Expected stdout | Live run | Trigger cases |
| --- | --- | --- | --- | --- |
| RAID log audit | [Prompt](raid-log-audit/prompt.md) | [Expected](raid-log-audit/expected.md) | [Record](raid-log-audit/runs.md) | [Triggers](raid-log-audit/evals/triggers.json) |
| RAID decision review | [Prompt](raid-decision-review/prompt.md) | [Expected](raid-decision-review/expected.md) | [Record](raid-decision-review/runs.md) | [Triggers](raid-decision-review/evals/triggers.json) |
