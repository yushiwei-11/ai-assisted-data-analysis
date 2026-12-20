---
name: profile-dataset
description: Review missing labels and quantify how an eligibility filter changes a rate. Use when comparing groups or auditing a reporting rule.
---

# Review an eligibility filter

1. Write down the unit of observation, the outcome, the cutoff and the fields required to measure it.
2. Count records and distinct IDs. Check for impossible timestamps and ambiguous labels. Stop if the meaning of a field is unclear.
3. Calculate the outcome for all eligible records, for records with the optional field and for those without it. Keep the cutoff fixed.
4. Reconcile both numerators and denominators across the two groups. Leave a rate undefined if its denominator is zero.
5. Subtract the overall rate from the filtered rate and multiply by 100 to report percentage points.
6. Explain which population each rate describes. Ask the reviewer to select a rule before adopting it.

## Example review prompt

Run `python analysis.py` and `python -m unittest -v`. Show the three fractions, explain why the rates differ and identify one decision that still requires human judgment.
