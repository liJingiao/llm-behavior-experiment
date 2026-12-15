# Second pass for unresolved evidence and final zeros

Use this request with the same target, page numbers, component criteria and the draft result. The output belongs in `reviews/PAPER-ID.json`. It is separate from the result JSON. A host with a native audit log can retain equivalent information directly.

> Reread the supplied target. Check page coverage against the physical PDF. For each provisional zero, identify the strongest plausible operation. Follow the unit, experiment and condition names through the methods, configurations, results, figures and appendix. Check implicit evidence and plausible alternatives. Recheck whether each positive quote actually supports the named component. Report corrections to the operator before finalizing. If a correction is needed, revise the original paper record first. Never force agreement with the draft. Once reconciled, return one review object in the format below for the final decisions. Give short factual notes in English. Do not invent reading coverage or pages.

| Field | Contents |
| --- | --- |
| `paper_id` | Exact result ID. |
| `pages_reviewed` | List of every verified physical page number once, beginning at 1. Record actual coverage only. |
| `missing_materials` | Array of descriptions of unavailable external supplements, or an empty array. Recover missing pages from the supplied paper before sign-off. |
| `zero_checks` | Object keyed by exactly the IDs still labeled 0. Every value has `pages` with the relevant physical page numbers, `lead` with the concrete operation or search path revisited and `missing` with the reason the criterion remains unmet. |

An abbreviated example for one entry inside `zero_checks` follows.

```json
{"C5":{"pages":[1,2],"lead":"Input length was held fixed.","missing":"No adjustment, stratification or nuisance term entered the analysis."}}
```

The complete synthetic [source](demo/sources/demo-01.txt), [result](demo/results/demo-01.json) and [review](demo/reviews/demo-01.json) show the division of information. Keep these files outside target sessions.
