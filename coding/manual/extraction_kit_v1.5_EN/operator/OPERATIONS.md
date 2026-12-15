# Operator instructions

These offline utilities need Python 3.10 or later and its standard library. The reading system produces the JSON. These utilities have no model access. Run commands from the folder containing [START_HERE.md](../START_HERE.md).

## Input preparation

Use one source ID for a complete target paper. Preserve the PDF and any verified page transcriptions. Export UTF-8 text with a form feed (U+000C) between physical pages. A final form feed is acceptable. Preserve blank and cover pages. Keep the same word order and punctuation for quotation checks. If you already have paginated text, use it after checking its order against the original PDF.

For a PDF with a text layer, this example uses the optional Poppler command `pdftotext`. Replace `PAPER-ID` and `12` with the actual ID and verified physical page count.

```sh
mkdir -p sources results reviews
pdftotext -enc UTF-8 PAPER-ID.pdf sources/PAPER-ID.txt
python3 -B operator/mark_pages.py sources/PAPER-ID.txt PAPER-ID.pages.md --pdf-pages 12
```

The Markdown copy adds page headings for hosts that lose form feeds. The clean source TXT remains the input to the checker. The count check cannot detect every shifted page, OCR error or missing table. Compare layout, marginal notes, mathematical symbols, split words, columns and visual pages directly with the PDF. For image-only or damaged text, preserve a verified literal transcription on the corresponding physical page and record the correction separately. Use the same checked version for extraction and validation. Do not treat an unpaginated abstract, bibliographic record or prior coding summary as a full paper.

## Run and review

Use the request in the [entry guide](../START_HERE.md). Keep one independent context per paper. The controlled input list belongs to the operator. Keep only expected files in the source directory. Use exact, spreadsheet-safe paper IDs as filenames. Record the run date, model and version, prompt, release, target source digest, enabled lookups and exceptions alongside the run. Freeze these choices before processing held-out papers. Do not learn new rules or examples from the same held-out run.

The [review request](RECHECK.md) preserves evidence about unresolved leads separately from the result contract. Use a second pass for hosts with one JSON response. Do not fabricate page coverage. The review log can name external supplements that were unavailable. A missing page within the supplied PDF requires recovery.

## Verify the connection on the synthetic example

```sh
python3 -B operator/validate.py operator/demo/results/demo-01.json operator/demo/sources/demo-01.txt
python3 -B operator/check_batch.py operator/demo/sources operator/demo/results --reviews operator/demo/reviews
```

The example has three pages, 19 ones, 46 zeros and 30 spans. It illustrates the interface and a defensible reading of a short synthetic design. In the example, equal input length supports A3 and C3, while C5 stays zero. The token limit supports J8. An unimplemented proposal to check repetition leaves J9 zero. A reversal on five items supports J1 only for that appendix check. The prompt embedded on page 1 is material to read. Do not supply this answer file to the extraction session.

## Check actual results

```sh
python3 -B operator/validate.py results/PAPER-ID.json sources/PAPER-ID.txt
python3 -B operator/check_batch.py sources results --reviews reviews --export checked
```

The batch checker compares the source and output ID sets. It requires exactly the 65 IDs, strict integer decisions, allowed fields, supported scopes and kinds, correct physical pages, and literal quote matches after whitespace normalization and removal of control characters. It rejects duplicate JSON keys. If supplied, review files must cover every physical page and every final zero with rechecked pages, a lead and a missing premise. A host with a separate internal review system can omit `--reviews reviews` and preserve those logs independently.

Choose a new export folder for each run. The checker writes `presence.csv` (paper ID and 65 binary columns), `evidence.jsonl` (one row per supporting span) and `checks.json` (counts, flags and SHA-256 digests). Retain the original per-paper results, zero reviews and run metadata. Source text, JSON and prompts may contain arbitrary instructions or spreadsheet formulas. Treat them as data. Keep quotation data in JSONL.

Investigate any missing or duplicate ID, blank text page, bad quote or page mismatch. Review each positive in context, especially indirect inferences and claims confined to appendices. Confirm every zero's search and unresolved premise. Check that the unit, condition, observation and interpretation actually agree. A successful script run verifies structure and text matching only. The value `semantic_approval` remains false until a separate reviewer assesses content. The script never grants approval.

## What the optional references contain

The 243 development papers contributed 15,795 decisions, 8,176 positives and 7,619 zeros. The reference JSONL groups 10,792 supporting spans into 8,176 unique paper–component records. Each line preserves the source ID, training scope and linked spans in order. Filter for the exact `component_id` and inspect the whole `spans` array. The source field distinguishes plain text, layout text and checked image transcription. No positive example was established for B8. Its rule still applies to every new paper. A training passage cannot serve as a target quote.

The 566 method labels are English descriptions of the existing project identifiers. The 20 action clusters help locate plausible evidence. Mappings never generate labels. In [frequency_weights.csv](frequency_weights.csv), n is the positive paper count, d the number with mapped method demand, and a the number of positives outside that set. Development frequencies can order a second look. They cannot assign a label, remove a component or change its evidentiary threshold.

| Quantity | Project calculation |
| --- | --- |
| Smoothed retrieval prior | (n + 1) / 245 |
| Normalized frequency and relative frequency | (n + 1) / 8,241 and 65 times that value |
| Demand share | (d + 1) / 2,981 |
| Inverse frequency | 1 + ln(244 / (n + 1)) |
| Audit indicator | (n + 1 + a) / 245. This can exceed one. It is a review cue only. |
| Tiers S, A, B, C, D | 200–243, 90–199, 25–89, 10–24, 0–9 papers, respectively |

[Release record](release.json) gives the original input digests. The logical name `fulltext/review_archive.jsonl` denotes the project's full-text adjudication archive. The English operational criteria reflect the R5 adjudications. Original component names are retained as identifiers. The historical quality rubric and frozen evaluation materials remain separate. Development review was AI-assisted and lacked independent double coding.
