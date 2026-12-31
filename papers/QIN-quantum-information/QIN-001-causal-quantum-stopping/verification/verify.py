"""Run from any directory. Only Python 3.10+ and its standard library are required."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((root/name).read_text(encoding="utf8"))


def require(value, why):
    if not value:
        raise ValueError(why)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    record = load("provenance.json")
    for name, checksum in record["sha256"].items():
        path = (root/name).resolve()
        require(path.is_relative_to(root), "Invalid path")
        data = path.read_bytes() if path.suffix == ".pdf" else path.read_text(encoding="utf8").encode()
        require(sha(data) == checksum, name)
    tex = (root/"paper/main.tex").read_text(encoding="utf8")
    body = tex.split(r"\section*{AI generation")[0] + tex[tex.index(r"\begin{thebibliography}"):]
    panel = load("review/votes.json")
    require(panel["scientific_sha256"] == sha(body.encode()), "Scientific text changed")
    require(set(panel["review"]) == {"rigor-astra-math","rigor-opus","science-astra","science-opus"},
            "Incomplete panel")
    claims = load("verification/claims.json")
    require(len(claims) == 12 and all(f"cl:{k}" in tex for k in claims), "Claim list")
    for name, row in panel["review"].items():
        require(row["verdict"] == "PASS" and row["tasks"] == [], "Outstanding objection")
        if name.startswith("rigor"):
            require(set(row["checks"]) == set(claims)-{"reset_model","finite_exchange_model"}, "Proof coverage")
        else:
            require("spectral_appendix" in row["checks"], "Missing appendix")
    retro = load("research-archive/v3/retrospective.json")
    placements = load("research-archive/v3/placement.json")
    keys = {str(i) for i in range(1,21)}
    require(set(retro["decisions"]) == set(placements) == keys, "Missing round")
    require(set(retro["votes"]) == {"astra","opus"} and
            all(set(v) == keys for v in retro["votes"].values()), "Missing full review")
    require(set(retro["advisory"]["neon"]) == keys-{"19","20"}, "Incorrect Gemini attribution")
    count = 0
    for i in range(1,21):
        graph = load(f"research-archive/records/cycles/{i:04}/snapshot/round-1/graph.json")
        entry = placements[str(i)]
        require(entry["graph"] == sha(json.dumps(graph,sort_keys=True).encode())
                and entry["entries"] == len(graph), "Changed graph")
        count += len(graph)
    require(count == 526 and load("review/run.json")["exploration_rounds_during_consolidation"] == 0,
            "Incorrect research history")
    meta = load("alphaxiv/metadata.json")
    require(meta["abstract"] == tex.split(r"\begin{abstract}")[1].split(r"\end{abstract}")[0].strip(),
            "Abstract mismatch")
    print("PASS  20 round graphs, 526 entries, 58 assessments, 12 labelled items, 4 final reviews")
    subprocess.run([sys.executable,"-B",str(root/"verification/check.py")],check=True)


if __name__ == "__main__":
    main()
