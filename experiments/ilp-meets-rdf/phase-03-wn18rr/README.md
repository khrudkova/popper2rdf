# Phase 3 · WN18RR case study

The reported case study compares Popper and RDFRules on an RDF representation of WN18RR with `verb_group` as the target relation. This directory contains the verified data and source for the runtime and returned-rule figures, along with the saved RDFRules configurations. The source dataset is described in the [WN18RR paper](https://doi.org/10.1609/AAAI.V32I1.11573).

## Figure data and rendering

- [Figure data and provenance](results/wn18rr_plot_provenance.json) records the source workbook hash, sheet and cell ranges, recorded values, and plotting values. Every plotted coordinate was checked against both manuscript versions. The full-size runtime and returned-rule counts also agree with the summary table.
- [Non-recursive figure](figures/wn18rr_non_recursive_review.tex) and [recursion-enabled figure](figures/wn18rr_recursive_review.tex) are the PGFPlots bodies used in the full article. The conference version wraps the same panels in sizing commands.

To render a figure, use `\usepackage{pgfplots}` and `\pgfplotsset{compat=1.18}` in a LaTeX document. From this directory, insert `\input{figures/wn18rr_non_recursive_review.tex}` or `\input{figures/wn18rr_recursive_review.tex}` in the document body. The plot sources embed the coordinates and use no external image or data files.

Runtime is in seconds on a logarithmic axis. Both recursive Popper configurations reached the 1,200-second budget. The figures show their recorded stops of 1,200.39 and 1,200.25 seconds. The unavailable Popper rule counts are recorded as `null`.

## Saved RDFRules configurations

| File | Configuration |
|---|---|
| [Non-recursive mining](config/rdfrules/wn18rr_pipeline_non_recursive.json) | Maximum rule length 6, excludes the target relation from rule bodies, standard confidence 0.9, data coverage pruning |
| [Recursion-enabled mining](config/rdfrules/wn18rr_pipeline_recursive.json) | Maximum rule length 6, standard confidence 0.9, data coverage pruning |
| [Recursion-enabled evaluation](config/rdfrules/wn18rr_pipeline_recursive_eval.json) | Maximum rule length 6, standard confidence 0.001, data coverage pruning and prediction-task evaluation |

These are the saved RDFRules inputs whose settings agree with the article. To load one in RDFRules, update `LoadGraph.parameters.path` in a local copy to point to a compatible graph file visible to the RDFRules server.

## Input and run provenance

Two byte-identical local copies of the saved full graph (`wn18rr.nt`) contain 89,869 distinct triples, including 1,181 `verb_group` triples. Their SHA-256 is `595ad4bf9de27b20ab6dc08e6d77bf7dd5eabf5daf6b00857a2bac9bed26ea10`. The graph bytes are omitted pending confirmation of the redistribution terms for that converted snapshot.

The exact cumulative subset files and matching Popper task files and per-run logs still need to be identified. The local partial-graph candidates did not establish the reported cumulative sample sequence and are omitted. The recorded figure data verify the published plots and the full-size runtime and rule-count entries. Reproducing the full run series and the predictive diagnostics requires the original run materials.
