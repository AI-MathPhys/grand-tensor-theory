"""Check the paper, disclosure, review, and release metadata without using a network."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

root=Path(__file__).resolve().parents[1]
def read(name):
    return json.loads((root/name).read_text(encoding='utf8'))

def digest(name):
    path=root/name
    data=path.read_bytes() if path.suffix=='.pdf' else path.read_text(encoding="utf8").encode('utf8')
    return hashlib.sha256(data).hexdigest()

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def main():
    record=read("provenance.json")
    for path,expected in record["sha256"].items():
        require(digest(path)==expected,"Check changed file "+path)
    require(digest("paper/main.pdf")==record["review"]["pdf_sha256"],"Check PDF")
    submission=read("alphaxiv/metadata.json")
    article=read("verification/article.json")
    claims=read("verification/claims.json")
    require(digest("verification/article.json")==record["review"]["reviewed_source_sha256"],"Article differs from final panel")
    require(digest("verification/claims.json")==record["source"]["final_graph_sha256"],"Claims differ from final panel")
    require(record["review"]["source_equivalence"],"Source comparison missing")
    tex=(root/"paper/main.tex").read_text(encoding="utf8")
    require(submission["authors"]==[] and record["manuscript"]["human_authors"]==[],"Human byline changed")
    require(article["title"]==submission["title"]==record["manuscript"]["title"],"Title mismatch")
    require(submission["abstract"]==article["abstract"],"Abstract mismatch")
    require(set(claims)==set(record["source"]["selection"]) and len(claims)==7,"Scope changed")
    for key in claims:
        require(tex.count(r"\label{cl:"+key+"}")==1,"Missing or repeated claim "+key)
    for key in read("verification/references.json"):
        require(tex.count(r"\bibitem{"+key+"}")==1 and r"\cite{"+key+"}" in tex,"Citation mismatch "+key)
    reports=read("review/votes.json")
    require(set(reports)=={"physics","rigor","novelty","exposition"},"Missing lens")
    panel="audit"+str(record["orchestrator"]["round"])
    decisions={k:{p:v["verdict"] for p,v in r["votes"].items()} for k,r in reports.items()}
    require(decisions==record["review"]["verdicts"]==read("review/run.json")["final_votes"],"Conflicting reports")
    evidence=[c for c in record["contributions"] if c["stage"]==panel and c["role"]=="audit" and c["outcome"]=="PASS"]
    require(len({(c["model"],c["duty"]) for c in evidence})==12,"Missing final panel receipts")
    for lens,r in reports.items():
        require(set(r["votes"])=={"astra-math" if lens=="rigor" else "astra","neon","opus"},"Missing model")
        for v in r["votes"].values():
            require(v["verdict"]=="PASS" and not v["tasks"] and set(v["claims"])==set(claims),"Incomplete panel")
    local=read("review/sections.json")
    expected={"abstract","introduction","alignment","figure-1","figure-2","math-1","math-2","math-3","math-4"}
    require(set(local)==expected and all(v["verdict"]=="PASS" and not v["edits"] for v in local.values()),"Pending local revision")
    require(not record["review"]["open_issues"],"Outstanding issue")
    require(record["orchestrator"]["verdict"]=="AUTOMATED_REVIEW_COMPLETE","Incomplete consolidation")
    require(read("review/run.json")["exploration_rounds_during_consolidation"]==0,"Unexpected exploration")
    require(set(submission["ai_disclosure"]["stages"])=={"idea","literature","analysis","writing","experiments"},"Stages")
    require({v["model"] for v in submission["ai_disclosure"]["tools"]}==
            {v["configured_id"] for v in record["models"]},"Disclosure mismatch")
    subprocess.run([sys.executable,"-B",str(root/"verification/check.py")],check=True)
    print("PASS  GTT-QIN-001 v2, seven claims, twelve final votes, checksums and submission metadata")

if __name__=="__main__":
    main()
