"""Build the public Grand Tensor AI site from the publication registry. Python 3.10+."""
from datetime import date, datetime, timezone
from email.utils import format_datetime
import hashlib
from html import escape as esc
import json
from pathlib import Path
import re
import shutil
from string import Template
import sys
from urllib.parse import quote, urlsplit
from xml.etree import ElementTree as ET

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
REPO = "https://github.com/AI-MathPhys/grand-tensor-theory"
HOME = "https://ai-mathphys.github.io/grand-tensor-theory/"
PUBLIC = {"preprint", "published", "journal", "conference", "released"}
LABELS = {"QIN": "Quantum information", "GEO": "Emergent geometry", "SPC": "Spectral theory",
          "OPR": "Response theory", "MIC": "Microscopic interactions", "CTL": "Quantum control",
          "REN": "Renewal theory", "MEM": "Collective memory", "ORG": "Self-organization",
          "LGT": "Lattice gauge theory", "ARI": "Arithmetic reconstruction", "ANT": "Number theory",
          "PDE": "Partial differential equations", "ALG": "Algebraic geometry",
          "APP": "Applications & Nature Portfolio"}


def read(path):
    return json.loads(path.read_text(encoding="utf8")) if path.is_file() else {}


def inside(directory, name):
    child = (directory / name).resolve()
    if not child.is_relative_to(directory.resolve()) or child == directory.resolve():
        raise ValueError(f"Invalid repository path {name!r}")
    return child


def url(address):
    parts = urlsplit(address)
    if parts.scheme != "https" or not parts.hostname or parts.username or parts.password or "\\" in address:
        raise ValueError(f"Expected a public HTTPS URL, got {address!r}")
    return address


def project_link(entry):
    return f'{REPO}/tree/main/{quote(entry["path"])}'


def publication(root, entry):
    """Only explicit public statuses qualify. A working PDF alone is never a release."""
    folder = inside(root / "papers", entry["path"].removeprefix("papers/"))
    record = read(folder / "provenance.json")
    deposit, release = record.get("deposit", {}), record.get("release", {})
    metadata = read(folder / "alphaxiv/metadata.json")
    pid = entry["id"]
    public = entry.get("public_url") or deposit.get("url") or release.get("public_url")
    if not public and entry.get("hal"):
        public = "https://hal.science/" + entry["hal"]
    alphaxiv = None
    if entry.get("alphaxiv"):
        alphaxiv = url("https://www.alphaxiv.org/abs/" + entry["alphaxiv"])
        public = public or alphaxiv
    if not public and entry.get("doi"):
        public = "https://doi.org/" + entry["doi"]
    authors = entry.get("authors") or deposit.get("authors") or metadata.get("authors")
    if not authors and record.get("system"):
        authors = [record["system"], *record.get("manuscript", {}).get("human_authors", [])]
    if not authors and entry.get("authorship") == "AI":
        authors = ["Grand Tensor AI"]
    if authors and (not isinstance(authors, list) or not all(isinstance(a, str) and a.strip() for a in authors)):
        raise ValueError(f"{pid}: expected an ordered list of author names")
    authors = authors or []
    when = entry.get("date") or entry.get("publication_date") or release.get("date") or deposit.get("date")
    if when:
        when = date.fromisoformat(when[:10])
    # A HAL deposit and an evolving working manuscript can have different proofs.
    pdf = entry.get("pdf") or deposit.get("file")
    if not pdf and entry.get("hal"):
        pdf = f'hal/{entry["hal"]}.pdf'
    if not pdf and not deposit and not entry.get("hal"):
        pdf = "paper/main.pdf"
    artifacts = {}
    for kind, source, dest in [
        ("pdf", pdf, "paper.pdf"),
        ("report", release.get("report") or "review/report.pdf", "review.pdf"),
        ("citation", "CITATION.cff", "CITATION.cff"),
    ]:
        if not source:
            continue
        path = inside(folder, source)
        if not path.is_file():
            continue
        if path.suffix.lower() == ".md" and kind == "report":
            continue
        if path.suffix.lower() != Path(dest).suffix.lower():
            raise ValueError(f"{pid}: unexpected {kind} extension")
        artifacts[dest] = path
    base = f"papers/{pid}/"
    pdf_url = base + "paper.pdf" if "paper.pdf" in artifacts else None
    if entry.get("pdf_sha256"):
        if not pdf_url or hashlib.sha256(artifacts["paper.pdf"].read_bytes()).hexdigest() != entry["pdf_sha256"]:
            raise ValueError(f"{pid}: website PDF differs from the confirmed deposit")
    if not pdf_url:
        alternative = entry.get("pdf_url") or deposit.get("download") or release.get("paper_url")
        pdf_url = url(alternative) if alternative else None
    report_url = base + "review.pdf" if "review.pdf" in artifacts else None
    if not report_url and release.get("report_url"):
        report_url = url(release["report_url"])
    if not report_url and (folder / "review/report.md").is_file():
        report_url = project_link(entry).replace("/tree/", "/blob/") + "/review/report.md"
    host = urlsplit(url(public)).hostname if public else ""
    venue = {"www.alphaxiv.org": "alphaXiv", "alphaxiv.org": "alphaXiv",
             "hal.science": "HAL", "doi.org": "DOI"}.get(host, "Publisher" if public else "Project")
    if host == "doi.org" and urlsplit(public).path.startswith("/10.5281/zenodo."):
        venue = "Zenodo"
    version = re.search(r"v[1-9]\d*$", entry.get("version") or "")
    return dict(id=pid, title=entry["title"], authors=authors, date=when, venue=venue,
                version=version[0] if version else "",
                series=entry["series"], status=entry["publication_status"],
                ai="Grand Tensor AI" in authors or entry.get("authorship") == "AI",
                link=public or project_link(entry), project=project_link(entry), pdf=pdf_url,
                alphaxiv=alphaxiv if venue != "alphaXiv" else None,
                report=report_url, artifacts=artifacts, abstract=metadata.get("abstract") or entry.get("abstract"))


def catalog(root):
    registry = read(root / "registry.json")
    papers = []
    for pid, entry in registry["papers"].items():
        if (not re.fullmatch(r"GTT-[A-Z0-9]+-[0-9]+", pid) or pid != entry["id"]
                or not entry["path"].startswith("papers/") or entry["series"] not in registry["series"]):
            raise ValueError(f"Invalid project entry: {pid}")
        inside(root / "papers", entry["path"].removeprefix("papers/"))
        if entry["publication_status"] in PUBLIC:
            papers.append(publication(root, entry))
    papers.sort(key=lambda p: p["date"] or date.min, reverse=True)
    return registry, papers


def icon(name):
    return f'<svg aria-hidden="true" class="icon"><use href="#i-{name}"/></svg>'


def row(paper):
    p = paper
    pid = p["id"]
    area = LABELS.get(p["series"], p["series"])
    date_html = ""
    if p["date"]:
        day = p["date"]
        date_html = f'<time datetime="{day.isoformat()}">{day.day} {day:%b %Y}</time>'
    if p["version"]:
        date_html += f'<small class="version">{p["version"]}</small>'
    names = ", ".join(esc(a) for a in p["authors"])
    links = []
    for target, label, glyph in ((p["pdf"], "PDF", "file"), (p["link"], p["venue"], "external"),
                                 (p["alphaxiv"], "alphaXiv", "external"),
                                 (p["report"], "Referee reports", "review")):
        if target:
            links.append(f'<a href="{esc(target)}">{icon(glyph)}{label}</a>')
    if p["abstract"]:
        links.append(f'<button class="read" aria-expanded="false" aria-controls="abstract-{pid}" hidden>{icon("chevron")}Abstract</button>')
    if "CITATION.cff" in p["artifacts"] or p["authors"]:
        links.append(f'<button class="cite" data-paper="{pid}" hidden>{icon("quote")}Cite</button>')
    year = str(p["date"].year) if p["date"] else ""
    citation = ". ".join(filter(None, (names, esc(p["title"]), esc(p["venue"]), year))) + ". " + esc(p["link"])
    download = (f'<a class="text-link" href="papers/{pid}/CITATION.cff" download="{pid}.cff">Download CFF</a>'
                if "CITATION.cff" in p["artifacts"] else "")
    summary = (f'<p class="abstract" id="abstract-{pid}" hidden>{esc(p["abstract"])}</p>'
               if p["abstract"] else "")
    return f"""
      <article class="paper" id="{pid}" data-author="{'ai' if p['ai'] else 'human'}"
               data-key="{esc(' '.join([pid, area, p['title'], *p['authors'], p['venue'], year]))}">
        <div class="cover" aria-hidden="true"><canvas data-series="{p['series']}" data-seed="{int(pid.split('-')[-1])}"></canvas></div>
        <div class="paper-body">
          <div class="meta"><span>{esc(area)}</span>{date_html}</div>
          <h3><a href="{esc(p['link'])}">{esc(p['title'])}</a></h3>
          <p class="authors">{names}</p>
          <div class="resources">{''.join(links)}</div>
          {summary}
          <dialog aria-labelledby="caption-{pid}">
            <form method="dialog"><button class="close" aria-label="Close citation">{icon("close")}</button></form>
            <h3 id="caption-{pid}">Cite this paper</h3>
            <p class="reference">{citation}</p>
            <div class="dialog-actions"><button class="copy primary">Copy citation</button>{download}</div>
          </dialog>
        </div>
        <a class="folder" aria-label="Project files for {pid}" title="Open project on GitHub" href="{esc(p['project'])}">{pid}{icon("external")}</a>
      </article>"""


def research(registry, released):
    groups = []
    for code, area in registry["series"].items():
        items = []
        for pid, entry in registry["papers"].items():
            if entry["series"] != code:
                continue
            href = "#" + pid if pid in released else project_link(entry)
            items.append(f'<li><a href="{esc(href)}">{esc(entry["title"])}</a>'
                         f'<small>{esc(entry["publication_status"] or "project")}</small></li>')
        groups.append(f'<details><summary><span>{code}</span>{esc(area["name"])}'
                      f'<b>{len(items)}</b>{icon("plus")}</summary><ul>{"".join(items)}</ul></details>')
    return "".join(groups)


def feed(papers):
    rss = ET.Element("rss", version="2.0")
    channel = ET.SubElement(rss, "channel")
    for key, value in (("title", "Grand Tensor AI"), ("link", HOME),
                       ("description", "Publications from the Grand Tensor Theory programme")):
        ET.SubElement(channel, key).text = value
    for p in papers:
        item = ET.SubElement(channel, "item")
        ET.SubElement(item, "title").text = p["title"]
        ET.SubElement(item, "link").text = p["link"]
        ET.SubElement(item, "guid").text = HOME + "#" + p["id"]
        ET.SubElement(item, "description").text = esc(p["abstract"] or ", ".join(p["authors"]))
        if p["date"]:
            dt = datetime.combine(p["date"], datetime.min.time(), tzinfo=timezone.utc)
            ET.SubElement(item, "pubDate").text = format_datetime(dt, usegmt=True)
    return ET.tostring(rss, encoding="utf-8", xml_declaration=True)


def build(root, output):
    registry, papers = catalog(root)
    if output.exists() and any(output.iterdir()):
        raise ValueError(f"Use a fresh output directory to avoid stale files: {output}")
    output.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SITE / "assets", output / "assets")
    for p in papers:
        for name, source in p["artifacts"].items():
            dest = output / "papers" / p["id"] / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, dest)
    template = Template((SITE / "index.html").read_text(encoding="utf8"))
    page = template.substitute(repo=REPO, home=HOME, count=len(papers),
                               papers="".join(map(row, papers)), total=len(registry["papers"]),
                               areas=len(registry["series"]), research=research(registry, {p["id"] for p in papers}))
    (output / "index.html").write_text(page, encoding="utf8")
    (output / "feed.xml").write_bytes(feed(papers))
    print(f"Built {len(papers)} publications from {len(registry['papers'])} projects.")


if __name__ == "__main__":
    build(ROOT, Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "_site")
