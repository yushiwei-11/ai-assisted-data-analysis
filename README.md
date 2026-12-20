# AI-Assisted Data Analysis

AI-assisted data analysis using OpenAI Codex, reusable agent skills, and human-in-the-loop validation.

## Project overview

A data-cleaning rule can change the answer to a question before a model ever runs. This project explores how to make those decisions visible when an AI agent helps prepare and analyze data.

The guiding question is simple. **Can a reviewer tell which records were removed, why they were removed, and how that choice affected the result?**

## Run the example

Use Python 3.10 or newer from the repository root. The example runs offline with the standard library. No API key or package installation is needed.

```bash
python analysis.py
python -m unittest -v
```

[analysis.py](analysis.py) generates 100 synthetic, resolved tickets with UTC timestamps. A ticket counts as on time if resolution took **24 hours or less**. The example excludes open tickets by design. [Six tests](test_analysis.py) cover the reported counts, the cutoff, missing labels, empty input, duplicates and invalid durations.

## Workflow

| Stage | Agent task | Human decision |
| --- | --- | --- |
| Define the question | Propose the fields needed for the analysis. | Decide which fields are essential and which are optional. |
| Profile the data | Summarize missing values, unexpected labels and duplicates. | Check unfamiliar values against the data dictionary. |
| Compare alternatives | Calculate results under different filtering rules. | Choose the rule that fits the question and explain why. |
| Review the result | Flag changes in record counts and unsupported claims. | Verify the evidence, correct mistakes and approve the interpretation. |

## Worked example

Suppose a team wants to measure the share of support requests resolved within one day. Some requests have no department label. Should the analysis exclude them?

The following numbers are illustrative and use synthetic data.

| Filtering rule | Resolved within one day | Total requests | Share |
| --- | ---: | ---: | ---: |
| Keep requests with valid timestamps | 80 | 100 | 80% |
| Also require a department label | 68 | 80 | 85% |

Requiring a department label raises the reported rate by **5 percentage points**. Only 12 of the 20 unlabeled requests met the cutoff (60%). Removing this lower-rate group raises the headline figure without changing a single resolution time.

For an overall resolution metric, I would keep all requests with valid timestamps. For a departmental breakdown, I would report the 20 unlabeled requests separately so that readers can reconcile the totals.

## Reusable checks

- Record row and column counts before and after every transformation.
- Flag any change in row count during column selection.
- Check whether labels such as `unknown` have a documented meaning before recoding them.
- Show the numerator and denominator alongside each percentage.
- Document the final decision and the evidence a reviewer used to make it.

## Tools and scope

OpenAI Codex can follow project instructions in [AGENTS.md](AGENTS.md) and reusable procedures in [SKILL.md](.agents/skills/profile-dataset/SKILL.md). Python can run the numerical checks. A human reviewer remains responsible for deciding whether a rule fits the question.

The Python script runs the calculations independently of Codex. The agent instructions guide a separate review of the assumptions and results.
