# Phase 1a · Rule correspondence

This experiment mines rules from the four benchmark datasets after conversion from Prolog to RDF. It compares the learned rules with the Popper or NumSynth solutions on the original Prolog datasets.

## RDF inputs

| Benchmark | Graph file | Distinct triples | Prolog source |
|---|---|---:|---|
| numeric-zendo1 | [numeric-zendo1.nt](../../../output/numeric-zendo1.nt) | 2,006 | [NumSynth example](https://github.com/celinehocquette/numsynth-aaai23/tree/main/numsynth/examples/numeric-zendo1) |
| numeric-zendo2 | [numeric_zendo2.nt](inputs/numeric_zendo2.nt) | 1,168 | [NumSynth example](https://github.com/celinehocquette/numsynth-aaai23/tree/main/numsynth/examples/numeric-zendo2) |
| trains1 | [trains1_popper_ver.nt](inputs/trains1_popper_ver.nt) | 29,503 | [Popper example](https://github.com/logic-and-learning-lab/Popper/tree/main/examples/trains1) |
| IMDb3 | [imdb3.nt](inputs/imdb3.nt) | 123,131 | [Popper example](https://github.com/logic-and-learning-lab/Popper/tree/main/examples/imdb3) |

Reconversion of the four original Prolog inputs with `popper2rdf` and RDFLib 7.6.0 reproduced the distinct triple sets in this table. The numeric-zendo1 graph reuses the copy already in the repository. Its filename uses a hyphen, while the archived pipeline uses an underscore in the server path.

## Run settings and recorded results

1. Use RDFRules 1.9.0 and copy the benchmark's `-rules.json` and `-eval.json` files from the [Phase 1a pipeline directory](../../../rdfrules-pipelines/).
2. Set `parameters.path` on each `LoadGraph` step to the corresponding graph file in the table. Use the path visible to the RDFRules server, including any container mount path.
3. Run the mining and evaluation pipelines. The archived configurations use standard confidence and evaluate predictions on the same converted graph used for mining. The IMDb3 Phase 1a scores refer to 3,726 retained non-reflexive positive pairs.

The [pipeline README](../../../rdfrules-pipelines/README.md) records the configurations and reported rules and scores. The input verification above checked triple sets and label counts. The historical RDFRules mining and scoring runs were not repeated as part of this verification.

The [Phase 1b archive](https://github.com/khrudkova/rdf2popper/tree/main/experiments/popper-tasks) contains the original and round-trip Popper or NumSynth results and the round-trip task files. Decoding the four graphs reproduced the archived ground facts and labeled examples. The numeric-zendo1 round-trip background also contains separately supplied arithmetic clauses.
