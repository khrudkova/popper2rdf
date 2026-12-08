# Experiments

## ILP Meets RDF

| Experiment | Materials in this repository |
| --- | --- |
| [Phase 1. Learned-rule correspondence](ilp-meets-rdf/phase-01-rule-correspondence/) | Verified converted RDF inputs and links to the archived RDFRules pipelines. |
| [Phase 2. Held-out prediction](ilp-meets-rdf/phase-02-held-out/) | Saved RDFRules predictions and instructions for recomputing the reported scores. |
| [Phase 3. WN18RR](ilp-meets-rdf/phase-03-wn18rr/) | Verified figure data and provenance for the recorded WN18RR measurements. |

The companion [rdf2popper experiment index](https://github.com/khrudkova/rdf2popper/tree/main/experiments) covers the Prolog round-trip and held-out Popper evaluations. The [existing Phase 1 pipeline location](../rdfrules-pipelines/) is linked from the paper.

## Adding an experiment

Use a study directory under `experiments/` and give each experiment its own README. Describe the inputs, settings, saved outputs, and commands needed to repeat the verified steps. Link to shared files from the experiment that uses them. The [upstream MIT license](ilp-meets-rdf/UPSTREAM-LICENSE.txt) applies to material derived from the Popper and NumSynth examples.
