"""Score the saved RDFRules predictions against the archived Prolog labels."""

import argparse
import csv
import json
import re
import sys
from pathlib import Path


EXAMPLE = re.compile(r"(pos|neg)\((\w+)\(([^()]*)\)\)\.")


def load_labels(path):
    labels = {}
    predicates = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("%"):
            continue
        match = EXAMPLE.fullmatch(line)
        if match is None:
            raise ValueError(f"Unsupported held-out example in {path}: {line}")
        label, predicate, arguments = match.groups()
        key = tuple(term.strip() for term in arguments.split(","))
        if key in labels:
            raise ValueError(f"Duplicate held-out example in {path}: {line}")
        labels[key] = label == "pos"
        predicates.add(predicate)

    arities = {len(key) for key in labels}
    if len(predicates) != 1 or len(arities) != 1 or not arities <= {1, 2}:
        raise ValueError(f"Expected a single unary or binary target in {path}")
    return labels, f"<{predicates.pop()}>", arities.pop()


def selected_boolean_predictions(tasks, predicate):
    predictions = {}
    for task in tasks:
        selected, = task["candidates"]
        triple = selected["triple"]
        target = task["predictionTask"]
        subject = target["c"]["s"]
        key = (subject.removeprefix("<").removesuffix(">"),)
        if (triple["predicate"] != predicate or target["p"] != predicate
                or triple["subject"] != subject or not isinstance(triple["object"], bool)
                or key in predictions):
            raise ValueError(f"Invalid unary prediction for {subject}")
        predictions[key] = triple["object"]
    return predictions


def predicted_pairs(tasks, predicate):
    return {
        tuple(triple[term].removeprefix("<").removesuffix(">") for term in ("subject", "object"))
        for task in tasks
        for candidate in task["candidates"]
        if (triple := candidate["triple"])["predicate"] == predicate
    }


def metrics(labels, positives):
    tp = sum(label and key in positives for key, label in labels.items())
    fn = sum(labels.values()) - tp
    fp = sum(not label and key in positives for key, label in labels.items())
    tn = len(labels) - tp - fn - fp
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else 0.0
    return tp, fn, tn, fp, f"{precision:.2f}", f"{recall:.2f}", f"{f1:.2f}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("popper_archive", type=Path, help="Phase 2 archive directory in rdf2popper")
    args = parser.parse_args()
    datasets = Path(__file__).resolve().parent / "datasets"
    results = csv.writer(sys.stdout, lineterminator="\n")
    results.writerow(("dataset", "TP", "FN", "TN", "FP", "precision", "recall", "f1"))
    for dataset in sorted(datasets.iterdir()):
        if not dataset.is_dir():
            continue
        label_path = args.popper_archive / "datasets" / dataset.name / "test_exs.pl"
        labels, predicate, arity = load_labels(label_path)
        tasks = json.loads((dataset / "test-prediction_tasks.json").read_text(encoding="utf-8"))
        if arity == 1:
            predictions = selected_boolean_predictions(tasks, predicate)
            if predictions.keys() != labels.keys():
                raise ValueError(f"Prediction subjects do not match test labels for {dataset.name}")
            positives = {key for key, label in predictions.items() if label}
        else:
            positives = predicted_pairs(tasks, predicate)
        results.writerow((dataset.name, *metrics(labels, positives)))


if __name__ == "__main__":
    main()
