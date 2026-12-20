# Instructions for analysis agents

Use synthetic examples only. Keep raw inputs unchanged and never publish real support records.

- Define the population and the time window before changing a filter.
- Use the procedure in [.agents/skills/profile-dataset/SKILL.md](.agents/skills/profile-dataset/SKILL.md) when reviewing a change in eligibility.
- Treat blank or whitespace-only department labels as missing. Confirm the meaning of any new placeholder with the reviewer.
- Stop on duplicate IDs or negative durations. Show undefined rates as N/A.
- Run `python analysis.py` and `python -m unittest -v` after edits. Report any failing checks.
- Separate measured differences from recommendations. Ask a human to approve changes to the reporting population.
