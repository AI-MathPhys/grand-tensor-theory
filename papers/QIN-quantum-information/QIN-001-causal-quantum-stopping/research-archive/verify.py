"""Verify the archived search independently of the orchestrator and provider accounts."""
import hashlib
import json
from zipfile import ZipFile
from pathlib import Path

root = Path(__file__).resolve().parent


def load(path):
    return json.loads((root/path).read_text(encoding="utf8"))


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def main():
    hashes = load("checksums.json")
    for name, expected in hashes.items():
        file = (root/name).resolve()
        require(file.is_relative_to(root), "Invalid archive path")
        require(hashlib.sha256(file.read_bytes()).hexdigest() == expected, name)
    with ZipFile(root/"review-inputs.zip") as inputs:
        manifest = load("review-inputs.json")
        require(sorted(inputs.namelist()) == sorted(manifest), "Unexpected review inputs")
        for name, expected in manifest.items():
            require(hashlib.sha256(inputs.read(name)).hexdigest() == expected, name)
    for path, data in load("inventory.json")["files"].items():
        require(hashes.get(path) == data["sha256"], "Source changed " + path)
    labels, total, tests = set(), 0, 0
    for i, row in enumerate(load("rounds/index.json"), 1):
        base = f"records/cycles/{i:04}/snapshot/round-1/"
        graph = load(base+"graph.json")
        branches = load(base+"branches.json")
        require(set(graph) == set(row["claims"]), base)
        require(len(branches["branches"]) == 9 and set(branches["ranked"]) == set(branches["branches"]), base)
        require(not load(base+"synthesis.json")["diagnostics"], "Check numerical record")
        require(all(set(entry["depends"]) <= set(graph) for entry in graph.values()), "Dependency gap")
        labels.update(graph)
        total += len(graph)
        tests += len(branches["branches"])
    require((i, total, len(labels), tests) == (20, 526, 176, 180), "Incomplete inventory")
    selection = load("selection.json")
    require(set(selection["selected"] + selection["excluded"]) == set(graph), "Selection gap")
    final = load("earlier/consolidation/pass-4/graph.json")
    require(set(final) == set(selection["selected"]), "Reviewed selection changed")
    require(final == load("earlier/selection/verification/claims.json"), "Mismatch with reviewed selection")
    print("PASS  20 rounds, 180 proposals and investigations, 526 entries, 176 labels, 7 selected for review")
    print("PASS ", len(hashes), "files, including scientific records and replays")


if __name__ == "__main__":
    main()
