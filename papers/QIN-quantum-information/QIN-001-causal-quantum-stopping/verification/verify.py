"""Run from any directory. Only Python 3.10+ and its standard library are required."""
from difflib import SequenceMatcher
import hashlib
import json
import re
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile

root = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((root/name).read_text(encoding="utf8"))


def require(value, why):
    if not value:
        raise ValueError(why)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def review_input(name):
    with ZipFile(root/"research-archive/review-inputs.zip") as inputs:
        return inputs.read(name).decode("utf8")


def main():
    record = load("provenance.json")
    for name, checksum in record["sha256"].items():
        path = (root/name).resolve()
        require(path.is_relative_to(root), "Invalid path")
        data = path.read_bytes() if path.suffix in {".pdf", ".zip"} else path.read_text(encoding="utf8").encode()
        require(sha(data) == checksum, name)
    for name, checksum in record["review_inputs_sha256"].items():
        require(sha(review_input(name).encode()) == checksum, name)
    tex = (root/"paper/main.tex").read_text(encoding="utf8")
    programme = "https://github.com/AI-MathPhys/grand-tensor-theory"
    project = programme + "/tree/main/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping"
    # The literature and prose checks predate the linked byline and shorter disclosure.
    # Reconstruct their complete input without editing the stored reviewer receipts.
    change = record["disclosure_revision"]
    before, disclosure = tex.split(r"\section*{AI generation and scientific provenance}")
    prose, table_start, rest = disclosure.partition(r"\medskip\noindent\textbf{Research and verification record}")
    linked = r"\href{" + programme + "}{Grand Tensor Theory}"
    require(table_start and before.count(linked) == 1 and linked in before.split(r"\author{")[1].splitlines()[0]
            and linked in prose and r"\href{" + record["orchestrator"]["repository"] + "}" in prose
            and r"\href{" + record["release"]["report_url"] + "}" in prose, "Disclosure links")
    checked_tex = (before.replace(linked,"Grand Tensor Theory",1)
                   + r"\section*{AI generation and scientific provenance}"
                   + change["previous_prose"] + table_start + rest)
    require(sha(checked_tex.encode()) == change["previous_tex_sha256"], "Changed scientific source")
    require(record["sha256"]["paper/main.pdf"] in (root/"alphaxiv/README.md").read_text(encoding="utf8"),
            "Outdated submission PDF checksum")
    table = tex.split("Research and verification record",1)[1].split(r"\bottomrule",1)[0]
    require(record["release"]["programme_url"] == programme and
            record["release"]["project_url"] == record["release"]["paper_folder_url"] == project and
            r"Research programme & \url{" + programme + "}" in table and
            r"Project folder & \href{" + project + "}" in table, "Project links")
    require(not re.search(r"\b(sessions?|rounds?|cycles?|iterations?)\b",table,re.I),
            "Keep run counts in the research history")
    abstract = tex.split(r"\begin{abstract}",1)[1].split(r"\end{abstract}",1)[0].strip()
    require(abstract == load("verification/article.json")["abstract"] ==
            load("alphaxiv/metadata.json")["abstract"], "Abstract metadata")
    edit = record["abstract_revision"]
    paragraph = tex.split(r"\begin{abstract}")[1].split(r"\end{abstract}")[0]
    require(abstract != edit["reviewed_abstract"] and sha(abstract.encode()) == edit["sha256"]
            and len(abstract.split()) == edit["words"] and paragraph == "\n"+abstract+"\n",
            "Changed abstract revision")
    repo = record["orchestrator"]["repository"]
    require(repo == "https://github.com/AI-MathPhys/paper-writer-orchestrator" and
            r"Paper Writer Orchestrator & \url{" + repo + "}" in tex, "Orchestrator URL")
    row = next(line for line in tex.splitlines() if line.startswith("Review and verification & "))
    for key in ("report", "verification"):
        path = record["release"][key]
        url = record["release"][key + "_url"]
        require(path in record["sha256"] and url.endswith("/" + path) and
                r"\href{" + url + "}" in row, "Missing paper-specific link " + key)
    body = tex.split(r"\section*{AI generation")[0] + tex[tex.index(r"\begin{thebibliography}"):]
    audited = review_input("technical-review/technical-audit.tex")
    historical = audited.split(r"\section*{AI generation")[0] + audited[audited.index(r"\begin{thebibliography}"):]
    require(record["manuscript"]["id"] == "GTT-QIN-001" and "Manuscript identifier & GTT-QIN-001" in tex,
            "Manuscript identifier")
    reports = load("review/referees.json")
    require(record["manuscript"]["target_journal"] == reports["target_journal"] == "Quantum"
            and r"Target journal & \emph{Quantum}" in tex, "Target journal")
    reviewed = review_input("referee-review/reviewed.tex")
    reviewed_body = reviewed.split(r"\section*{AI generation")[0] + reviewed[reviewed.index(r"\begin{thebibliography}"):]
    v5 = load("review/prior-referees.json")
    require(sha(re.sub(r"(?m)^\\author\{[^\n]*\}$", r"\\author{}", reviewed_body).encode())
            == v5["manuscript_sha256"], "Changed reviewed v5 source")
    # Restore just the three edited passages before checking the original referee digest.
    prior = load("review/referee-passages.json")
    require(prior["commit"] == edit["reviewed_commit"], "Wrong source for referee passages")
    referee_body = body.replace(paragraph, "\n"+edit["reviewed_abstract"]+"\n", 1)
    for key, start, end in (
            ("introduction", r"\section{Introduction}", r"\section{Exact reset from successive emissions}"),
            ("discussion", r"\section{Discussion}", r"\write16{PWO-SECTION:body-end:\thepage}")):
        prefix, rest = referee_body.split(start)
        current, suffix = rest.split(end)
        require(current != prior[key], "Expected revised "+key)
        referee_body = prefix + start + prior[key] + end + suffix
    referee_body = re.sub(r"(?m)^\\author\{[^\n]*\}$", r"\\author{}", referee_body)
    main, tail = body.split(r"\begin{thebibliography}",1)
    bibliography, supplement = tail.split(r"\end{thebibliography}",1)
    require(tex.index(r"\section{Discussion}") < tex.index(r"\section*{AI generation")
            < tex.index(r"\begin{thebibliography}") < tex.index(r"\appendix") and
            re.match(r"\s*\\clearpage\s*\\appendix\s*\\section\*\{Guide to the appendices\}",supplement),
            "Expected disclosure, references, and a new appendix page with its own introduction")
    prose = main + supplement
    require("?" not in prose, "Check question in scientific text")
    references = load("verification/references.json")
    keys = list(dict.fromkeys(k.strip() for group in re.findall(r"\\cite\{([^}]+)\}",prose)
                              for k in group.split(",")))
    require(keys == list(references) == re.findall(r"\\bibitem\{([^}]+)\}",bibliography),
            "Citations, source records and bibliography must agree in first-use order")
    require(not re.search("unpublished|github|monograph",bibliography,re.I), "Non-scholarly reference")
    sources = load("verification/literature-audit.json")
    require(sources["manuscript"] == sha(json.dumps(checked_tex,sort_keys=True).encode()) and
            set(sources["sources"]) == set(keys) and set(sources["areas"]) ==
            {"closest","foundations","adjacent","recent"}, "Changed literature coverage")
    for key in keys:
        entry = references[key]
        evidence = sources["sources"][key]
        item = bibliography.split(r"\bibitem{"+key+"}",1)[1].split(r"\bibitem",1)[0]
        require(entry["public_url"] == evidence["url"] and entry["public_url"] in item
                and entry["public_url"].startswith(("https://arxiv.org/abs/",
                    "https://digicoll.lib.berkeley.edu/record/"))
                and entry["public_sha256"] == evidence["sha256"] and evidence["pages_extracted"] > 0
                and entry["title"] == evidence["title"] and entry["id"] == evidence["id"]
                and (not entry.get("doi") or "https://doi.org/"+entry["doi"] in item),
                "Incorrect scholarly edition for "+key)
    print("Checked",len(keys),"public edition records. Coverage verdict",sources["status"])
    framing = load("review/literature-framing.json")
    require(sources["status"] == framing["status"] == "PASS" and not framing["tasks"] and
            framing["manuscript"] == sources["manuscript"] and
            framing["audit"] == sha(json.dumps(sources,sort_keys=True).encode()),
            "Framing review needs the final paper and its passing literature audit")
    passages = {"introduction":prose.split(r"\section{Introduction}",1)[1].split(r"\section{",1)[0],
                "discussion":prose.split(r"\section{Discussion}",1)[1].split(r"\appendix",1)[0]}
    require(set(framing["sections"]) == set(passages),"Missing section assessment")
    for name,row in framing["sections"].items():
        answer = row["answer"]
        require(row["output"] == sha(json.dumps(answer,sort_keys=True).encode()) and
                not answer["task"].strip() and set(answer["keys"]) <= set(keys) and
                " ".join(answer["quote"].split()) in " ".join(passages[name].split()),
                "Changed section assessment for "+name)
    intro = " ".join(passages["introduction"].split())
    anchors = framing["sections"]["introduction"]["answer"]["intro_order"]
    positions = []
    for stage in ("field", "challenge", "prior", "limitation", "contribution"):
        phrase = " ".join(anchors[stage].split())
        require(phrase and intro.count(phrase) == 1, "Missing introduction evidence for "+stage)
        positions.append(intro.index(phrase))
    require(positions == sorted(set(positions)) and
            positions[-2] < intro.index(r"\paragraph{Our contribution.}") < positions[-1],
            "The contribution must follow the open problem and prior approaches with their limitations")
    print("PASS  Introduction order and independent introduction and discussion checks")
    continuity = load("review/prose-review.json")
    require(continuity["status"] == "PASS" and not continuity["tasks"] and
            continuity["manuscript"] == sources["manuscript"], "Stale prose review")
    sections = {"abstract":abstract}
    for i,part in enumerate(re.split(r"(?=\\section\*?\{)",prose)[1:],1):
        title = re.match(r"\\section\*?\{([^}]+)",part)[1]
        sections[f"{i}. {title}"] = part
    require(len(sections)==15 and set(continuity["sections"])==set(sections), "Missing prose assessment")
    for name,row in continuity["sections"].items():
        answer = row["answer"]
        require(row["output"] == sha(json.dumps(answer,sort_keys=True).encode()) and
                answer["assessment"].strip() and not answer["task"].strip() and
                answer["quote"].strip() and
                " ".join(answer["quote"].split()) in " ".join(sections[name].split()),
                "Changed continuity review for "+name)
    print("PASS  Current abstract, introduction, discussion and section continuity through Appendix D")
    require(sha(referee_body.encode()) == reports["manuscript_sha256"] ==
            record["review"]["referee_source_sha256"], "Changed referee manuscript")
    models = {"opus":"claude-opus-5-6","astra-math":"gpt-6.3-astra","neon":"gemini-4-neon"}
    pending = set(reports["pending"])
    votes = record["review"]["recommendations"]
    require(not pending and not record["review"]["pending"] and
            set(reports["reviewers"]) == set(votes) == {"opus","astra-math"}, "Incomplete panel")
    report = (root/"review/report.md").read_text(encoding="utf8")
    for name, item in reports["reviewers"].items():
        row = item["report"]
        require(item["model"][1] == models[name] and votes[name] == row["recommendation"]
                and item["output"] == sha(json.dumps(row, sort_keys=True).encode()), "Referee " + name)
        require(all(s in report for s in (row["summary"], row["assessment"], *row["major"],
                    *row["minor"], row["rationale"], row["recommendation"])), "Missing comments")
    panel = load("review/votes.json")  # historical v4 technical assessments
    require(panel["scientific_sha256"] == sha(historical.encode()), "Historical scientific text changed")
    require(set(panel["review"]) == {"rigor-astra-math","rigor-opus","science-astra","science-opus"},
            "Incomplete panel")
    claims = load("verification/claims.json")
    require(len(claims) == 25 and set(claims)==set(re.findall(r"\\label\{cl:(\w+)\}",tex)), "Claim list")
    for key, claim in claims.items():
        start = tex.split(r"\label{cl:"+key+"}",1)[1]
        block = start.split(r"\end{"+claim["kind"]+"}",1)
        require(len(block)==2 and claim["statement"]==block[0].strip(), "Statement "+key)
        if claim["proof"]:
            proof = block[1].split(r"\begin{proof}",1)[1].split(r"\end{proof}",1)[0].strip()
            require(proof == claim["proof"], "Proof "+key)
    for name, row in panel["review"].items():
        require(row["verdict"] == "PASS" and row["tasks"] == [], "Outstanding objection")
        if name.startswith("rigor"):
            require(set(row["checks"]) == set(claims)-{"graph_rank","exact_cost","timing"}, "Historical proof coverage")
        else:
            require("spectral_appendix" in row["checks"], "Missing appendix")
    retro = json.loads(review_input("scope-review/retrospective.json"))
    placements = load("research-archive/scope-review/placement.json")
    keys = {str(i) for i in range(1,21)}
    require(set(retro["decisions"]) == set(placements) == keys, "Missing round")
    require(set(retro["votes"]) == {"astra","opus"} and
            all(set(v) == keys for v in retro["votes"].values()), "Missing full review")
    require(set(retro["advisory"]["neon"]) == keys-{"19","20"}, "Incorrect Gemini attribution")
    audit = load("research-archive/technical-review/coverage.json")
    require(audit["sha256"] == sha(audited.encode()) and audit["status"]=="PASS" and not audit["tasks"],
            "Missing coverage or changed manuscript")
    wanted = {k+"-"+m for k in keys for m in ("chair","astra","opus")}
    wanted.update(k+"-neon" for k in keys-{"19","20"})
    wanted.update({"8-detail","20-detail"})
    for role in ("candidates","expansion","companion","coverage"):
        require(set(audit[role])==wanted, "Missing assessment in "+role)
    for k,row in audit["coverage"].items():
        require(row["reason"] and row["action"] in {"INCLUDE","OMIT","HOLD","SPLIT"},k)
        if row["action"]=="INCLUDE":
            passage=" ".join(row["quote"].split())
            require(len(passage)>=20 and passage in " ".join(historical.split()),k)
        if row["action"]=="SPLIT":
            vote=audit["companion"][k]
            require(vote["action"]=="SPLIT" and all(vote[a] for a in
                    ("question","claim","evidence","independence")),k)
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
    article = load("verification/article.json")
    require(article["abstract"] == meta["abstract"] and
            article["sections"] == re.findall(r"\\section\{([^}]+)\}", body), "Article metadata mismatch")
    previous = load("review/initial-referees.json")["reviewers"]
    first = load("review/first-reread.json")
    draft = review_input("referee-review/first-read.tex")
    draft = draft.split(r"\section*{AI generation")[0] + draft[draft.index(r"\begin{thebibliography}"):]
    require(first["manuscript_sha256"] == sha(re.sub(r"(?m)^\\author\{[^\n]*\}$",r"\\author{}",draft).encode()),
            "First reread text mismatch")
    responses = (root/"review/prior-responses.md").read_text(encoding="utf8")
    current = (root/"review/responses.md").read_text(encoding="utf8")
    initial = load("review/revision-first-read.json")
    first_tex = review_input("revision/first-read.tex")
    first_body = first_tex.split(r"\section*{AI generation")[0]+first_tex[first_tex.index(r"\begin{thebibliography}"):]
    require(initial["manuscript_sha256"] == sha(re.sub(r"(?m)^\\author\{[^\n]*\}$",r"\\author{}",first_body).encode()),
            "Changed first v6 source")
    for i,model in enumerate(("opus","astra-math"),1):
        for kind in ("major","minor"):
            for j, comment in enumerate(previous[model]["report"][kind],1):
                require(f"### R{i} {kind} {j}" in responses and comment in responses, "Missing response")
            for j, comment in enumerate(first["reviewers"][model]["report"][kind],1):
                require(f"### Reread R{i} {kind} {j}" in responses and comment in responses, "Missing reread response")
            for j, comment in enumerate(v5["reviewers"][model]["report"][kind],1):
                require(f"### R{i} {kind} {j}" in current and comment in current, "Missing v6 response")
            for j, comment in enumerate(initial["reviewers"][model]["report"][kind],1):
                require(f"### Revision R{i} {kind} {j}" in current and comment in current, "Missing first v6 response")
    second = load("review/revision-second-read.json")
    second_tex = review_input("revision/second-read.tex")
    second_body = second_tex.split(r"\section*{AI generation")[0]+second_tex[second_tex.index(r"\begin{thebibliography}"):]
    require(second["manuscript_sha256"] == sha(re.sub(r"(?m)^\\author\{[^\n]*\}$", r"\\author{}",second_body).encode()),
            "Changed second v6 source")
    for i,model in enumerate(("opus","astra-math"),1):
        for kind in ("major","minor"):
            for j, comment in enumerate(second["reviewers"][model]["report"][kind],1):
                require(f"### Second Revision R{i} {kind} {j}" in current and comment in current, "Missing second v6 response")
    writing = load("review/section-writing.json")
    targets = {"abstract","introduction","discussion",*(f"section-{i}" for i in range(2,9)),
               *(f"appendix-{c}" for c in "abcd")}
    require(set(writing) == targets, "Incomplete writing pass")
    polish = load("review/section-polish.json")
    require(set(polish) == {"abstract","introduction","section-3","section-5","section-7","section-8","appendix-c"},
            "Incomplete writing recheck")
    clarified = load("review/clarifications.json")
    require(set(clarified)=={"abstract","introduction","section-2",*(f"section-{i}" for i in range(4,9))},
            "Incomplete final writing pass")
    literature = load("review/literature-writing.json")
    require(set(literature)=={"introduction","section-2","section-3","section-4","section-5",
                              "section-7","section-8","discussion"}, "Missing literature writing check")
    for key, item in (*writing.items(), *polish.items(), *clarified.items(), *literature.items()):
        require(item["unit"] == key and item["model"][1] in models.values() and
                item["output"] == sha(json.dumps(item["answer"],sort_keys=True).encode()),
                "Changed writing feedback for "+key)
    print("PASS  Technical history, 20 round graphs, 526 entries, 80 recommendations, 4 technical checks")
    print("PASS  Reviewed source, 25 labelled results, 37 writing records and three historical response rounds")
    print(f"Verified {len(votes)} earlier journal-style reports. No new referee verdict or editorial decision.")
    subprocess.run([sys.executable,"-B",str(root/"verification/check.py")],check=True)


if __name__ == "__main__":
    main()
