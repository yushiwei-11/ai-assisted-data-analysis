# AI-Assisted Data Analysis

AI-assisted data analysis using OpenAI Codex, reusable agent skills, and human-in-the-loop validation.

## Project overview

A data-cleaning rule can change the answer to a question before a model ever runs. This project explores how to make those decisions visible when an AI agent helps prepare and analyze data.

The guiding question is simple. **Can a reviewer tell which records were removed, why they were removed, and how that choice affected the result?**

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

Requiring a department label raises the reported rate by **5 percentage points**. The service team did exactly the same work under both calculations. Only the set of requests changed.

For an overall response metric, I would keep all requests with valid timestamps. For a departmental breakdown, I would report the 20 unlabeled requests separately so that readers can reconcile the totals.

## Reusable checks

- Record row and column counts before and after every transformation.
- Flag any change in row count during column selection.
- Check whether labels such as `unknown` have a documented meaning before recoding them.
- Show the numerator and denominator alongside each percentage.
- Document the final decision and the evidence a reviewer used to make it.

## Tools and scope

OpenAI Codex can follow project instructions in `AGENTS.md` and reusable procedures in `SKILL.md`. Python can run the numerical checks. A human reviewer remains responsible for deciding whether a rule fits the question.

This repository currently contains a workflow overview and a worked example. A future version could turn the checks into automated tests against synthetic datasets.
