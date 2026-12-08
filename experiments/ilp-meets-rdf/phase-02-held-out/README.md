# Phase 2 · Held-out evaluation with RDFRules

This archive supports the Phase 2 held-out results in *ILP Meets RDF*. Each dataset directory contains the original RDFRules 1.9.0 pipeline definitions, the converted inputs, and the saved predictions used in the paper. The experiment files are independent of the converter implementation.

| File | Contents |
| --- | --- |
| `train.nt`, `test.nt` | Saved converted train and test partitions. Their triple sets match conversion of the corresponding archived Prolog splits. |
| `train-rules.json` | Pipeline for mining rules on the training partition. |
| `test-eval.json` | Pipeline for generating and evaluating the held-out prediction tasks. |
| `test-prediction_tasks.json` | Saved prediction tasks used to compute the reported classification scores. |

The Zendo inputs originate from the [NumSynth examples](https://github.com/celinehocquette/numsynth-aaai23/tree/main/numsynth/examples). The trains1 and IMDb3 inputs originate from the [Popper examples](https://github.com/logic-and-learning-lab/Popper/tree/v4.3.0/examples). The files use the converters' legacy N-Triples-like serialization.

## Reproduce the reported scores

Use the separately archived test labels from the [Phase 2 Popper archive](https://github.com/khrudkova/rdf2popper/tree/main/experiments/ilp-meets-rdf/phase-02-held-out). With `popper2rdf` and `rdf2popper` checked out as sibling directories, run this from `popper2rdf` using Python 3.9 or later:

```bash
python experiments/ilp-meets-rdf/phase-02-held-out/score.py ../rdf2popper/experiments/ilp-meets-rdf/phase-02-held-out
```

For numeric-zendo1, numeric-zendo2, and trains1 the scorer compares each selected Boolean value with the independent label for that subject. For IMDb3 it compares the distinct predicted `<f>` pairs with the complete labeled test set. A labeled pair absent from those predictions is counted as a negative prediction. This reproduces the article's classification counts from the saved exports.

| Dataset | TP | FN | TN | FP | Precision | Recall | F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| numeric-zendo1 | 6 | 0 | 5 | 1 | 0.86 | 1.00 | 0.92 |
| numeric-zendo2 | 4 | 2 | 4 | 2 | 0.67 | 0.67 | 0.67 |
| trains1 | 79 | 0 | 122 | 0 | 1.00 | 1.00 | 1.00 |
| IMDb3 | 595 | 220 | 23,546 | 0 | 1.00 | 0.73 | 0.84 |

## Use the saved pipelines

In copies of the pipeline JSONs, set the `LoadGraph` step's `parameters.path` to the corresponding `train.nt` and the `Predict` step's `parameters.testPath` in `test-eval.json` to `test.nt`. Both paths must be accessible from the RDFRules server. The saved files retain the original server path values and the original settings, including merging the test and training background for prediction. The exact reported scores can be checked directly from the saved prediction tasks using the command above.
