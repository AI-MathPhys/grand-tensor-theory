"""Compare the reviewed source with the reading copy and verify the file record."""
from pathlib import Path
import hashlib
import json
import re

root = Path(__file__).resolve().parent
def content(name):
    p = root / name
    return p.read_bytes() if p.suffix == ".pdf" else p.read_text(encoding="utf8").encode("utf8")

def parts(name):
    tex = content(name).decode("utf8")
    body = tex.split(r"\begin{document}", 1)[1].split(r"\begin{thebibliography}", 1)[0]
    science = body.split(r"\section*{AI generation and scientific provenance}", 1)[0]
    return (re.search(r"\\title(?:\[[^\]]*\])?\{([^}]+)\}", tex).group(1),
            science.strip(), tex.split(r"\begin{thebibliography}", 1)[1].strip())

def check(condition, message):
    if not condition:
        raise ValueError(message)

def verify():
    record = json.loads(content("provenance.json"))
    for name, digest in record["sha256"].items():
        check(hashlib.sha256(content(name)).hexdigest() == digest, "Changed file " + name)
    run = json.loads(content("review/run.json"))
    check(record["sha256"]["paper/main.pdf"] == run["reviewed_pdf_sha256"], "Wrong PDF")
    check(parts("paper/main.tex") == parts("reading-copy/main.tex"), "Scientific source differs")
    check(all(v == "PASS" for v in run["votes"]["Draft 2"].values()), "Panel mismatch")
    check(run["verdict"] == "PAUSED" and run["repairs"] == 2, "Controller decision mismatch")
    print("Verified manuscript source equivalence, final panel, pause and recorded file hashes.")

if __name__ == "__main__":
    verify()
