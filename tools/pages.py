"""Generate a private, subpath-safe GitHub Pages artifact from reviewed sources."""
import argparse
import csv
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import re
from string import Template
from urllib.parse import urlsplit

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
DOCS = {
    "docs/setup.md": "setup",
    "docs/speedup.md": "speedup",
    "docs/pressense.md": "pressense",
    "docs/demo.md": "demo",
    "docs/evidence/README.md": "evidence",
    "docs/workflow-evidence.md": "checks",
    "example/START-HERE.md": "room-guide",
    "examples/github/README.md": "ci",
    "templates/run.md": "run",
    "templates/issue.md": "issue",
    "skills/suat/references/evidence.md": "coverage",
    "skills/suat/references/live-smoke.md": "live",
}
SKILLS = ("suat", "max-mode", "ultra-mode")
for skill in SKILLS:
    DOCS[f"skills/{skill}/README.md"] = skill
    DOCS[f"skills/{skill}/SKILL.md"] = skill + "-rules"
FILES = ["assets/mark.svg", "assets/retry.svg", "assets/impact.svg", "examples/github/suat.yml",
         "docs/feature-output.txt", "docs/demo-output.txt", "docs/lesson-output.txt"]
FILES += [f"docs/evidence/{name}.csv" for name in ("rounds", "issues", "coverage", "packages", "timing")]
ROUTES = {path: slug + ".html" for path, slug in DOCS.items()}
ROUTES.update({path: Path(path).name for path in FILES})


def read(name):
    return (ROOT / name).read_text(encoding="utf8")


def need(ok, message):
    if not ok:
        raise SystemExit(message)


def target(source, href):
    if href.startswith("https://"):
        return href
    file, _, fragment = href.partition("#")
    path = ((ROOT / source).parent / file).resolve().relative_to(ROOT).as_posix() if file else source
    if path == "README.md":
        if fragment == "install-from-a-checkout":
            return "setup.html#manual-installation"
        need(not fragment, href)
        return "index.html#install"
    need(path in ROUTES, f"Unlisted link in {source}: {href}")
    return ROUTES[path] + ("#" + fragment if fragment else "")


def render(source, content):
    md = MarkdownIt("commonmark", {"html": False}).enable("table")
    tokens = md.parse(content)
    for i, block in enumerate(tokens):
        if block.type == "heading_open":
            slug = re.sub("[^a-z0-9 -]", "", tokens[i+1].content.lower()).replace(" ", "-")
            block.attrSet("id", slug)
        for token in block.children or []:
            if token.type in ("link_open", "image"):
                key = "href" if token.type == "link_open" else "src"
                token.attrSet(key, target(source, token.attrGet(key)))
    return md.renderer.render(tokens, md.options, {})


def article(source):
    content = read(source)
    if content.startswith("---\n"):
        content = content.split("---\n", 2)[2]
    title = content.splitlines()[0].lstrip("# ")
    html = render(source, content)
    html = html.replace("<table>", '<div class="table" tabindex="0"><table>').replace(
        "</table>", "</table></div>")
    category = "Speedup" if any(x in source for x in ("speedup", "max-mode", "ultra-mode")) else "S.UAT"
    return title, ('<main id="main" class="article wrap"><a class="breadcrumb" '
                   f'href="index.html#guides">Guides &nbsp; / &nbsp; {category}</a>'
                   f'<article>{html}</article></main>')


def campaign():
    with (ROOT / "docs/evidence/timing.csv").open(encoding="utf8", newline="") as stream:
        rows = list(csv.DictReader(stream))

    def time(phase, number):
        subset = [int(r["elapsed_ms"]) for r in rows if r["phase"] == phase and r["round"] == number]
        need(subset and sorted(subset) == subset and subset[0] == 0, "Review campaign rows")
        return subset[-1]

    def pair(phase, start, end):
        before, after = time(phase, start), time(phase, end)
        result = []
        for index, ms in enumerate([before, after]):
            minutes, secs = divmod(round(ms / 1000), 60)
            width = round(100 * ms / max(before, after), 2)
            label = ["Earlier", "Revised"][index]
            result.append(f'<div class="bar"><span>{label}</span><b>{minutes}:{secs:02}</b>'
                          f'<div class="track"><i style="width:{width}%"></i></div></div>')
        return "".join(result)
    return pair("verification", "09", "13"), pair("schedule", "16", "17")


def homepage():
    timed, schedule = campaign()
    pages = {s: read(f"skills/{s}/README.md") for s in SKILLS}
    # The documented planning prompts, installation source and example outputs own the copy.
    prompts = {s: escape(re.search(r"^> (.+)$", content, re.M).group(1)) for s, content in pages.items()}
    controls, plans = [], []
    for s in SKILLS:
        label = pages[s].splitlines()[0][2:]
        controls.append(f'<button type="button" data-show="{s}" aria-controls="{s}" '
                        f'aria-pressed="{str(s == SKILLS[0]).lower()}">{escape(label)}</button>')
        plans.append(f'<div id="{s}" class="plan"><div class="cmd"><code>npx skills@1.12.2 add . --skill {s}</code>'
                     f'<button type="button" data-copy>Copy command</button></div>'
                     f'<h3>Try a planning prompt</h3><p>{prompts[s]}</p>'
                     f'<a href="{s}.html">Read the {escape(label)} guide</a></div>')
    lesson = read("docs/lesson-output.txt").splitlines()
    need(len(lesson) == 6 and lesson[0].startswith("seeded") and lesson[3].startswith("corrected"),
         "Review the changed teaching output")
    output = []
    for start, name in [(1, "seeded"), (4, "corrected")]:
        lines = []
        for line in lesson[start:start+2]:
            command, observed = line.split(" -> ")
            lines.append(f'<dt>{escape(command)}</dt><dd>{escape(observed)}</dd>')
        output.append(f'<dl id="{name}">{"".join(lines)}</dl>')
    steps = pages["suat"].split("## Run a round\n", 1)[1].strip().split("\n\n")[0]
    return Template(read("site/home.html")).substitute(
        timed=timed, schedule=schedule, commands="".join(controls), plans="".join(plans),
        workflow=render("skills/suat/README.md", steps), lesson="".join(output),
        tagline=escape(re.search(r"<strong>([^<]+)</strong>", read("README.md")).group(1)),
        public_install=escape(re.search(r"^npx skills add [^\n]+ --skill suat$", read("README.md"), re.M).group(0)),
        max_intro=escape(pages["max-mode"].split("\n\n")[1]),
        ultra_intro=escape(pages["ultra-mode"].split("\n\n")[1]))


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.urls, self.controls = set(), [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            need(a["id"] not in self.ids, f"Duplicate id: {a['id']}")
            self.ids.add(a["id"])
        for key in ("href", "src"):
            if key in a:
                self.urls.append(a[key])
        if "aria-controls" in a:
            self.controls.append(a["aria-controls"])


def build():
    output = {ROUTES[name]: (ROOT / name).read_bytes() for name in FILES}
    frame = Template(read("site/frame.html"))
    pages = {"index.html": ("The Skill Gap", homepage())}
    for source, slug in DOCS.items():
        title, body = article(source)
        pages[slug + ".html"] = (title + " · The Skill Gap", body)
    for name in ("site.css", "site.js"):
        output[name] = (ROOT / "site" / name).read_bytes()
    output[".nojekyll"] = b""
    links = {}
    for name, (title, content) in pages.items():
        html = frame.substitute(title=escape(title), content=content)
        output[name] = html.encode()
        links[name] = Links()
        links[name].feed(html)
    count = 0
    for name, page in links.items():
        need(set(page.controls) <= page.ids, f"Missing control in {name}")
        for url in page.urls:
            if url.startswith("https://"):
                continue
            ref = urlsplit(url)
            path = ref.path or name
            need(path in output and not ref.netloc and not ref.scheme, f"{name}: {url}")
            if ref.fragment:
                need(path in links and ref.fragment in links[path].ids, f"{name}: {url}")
            count += 1
    print(f"{len(pages)} HTML pages, {count} internal references checked")
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail on missing, stale or unexpected files")
    parser.add_argument("--out", type=Path, default=ROOT / "build/pages")
    args = parser.parse_args()
    folder = args.out.resolve()
    need(folder.is_relative_to((ROOT / "build").resolve()) and folder != (ROOT / "build").resolve(),
         "Choose a subdirectory of build/")
    result = build()
    if args.check:
        need(folder.is_dir() and {p.name for p in folder.iterdir()} == set(result), "Page inventory differs")
        for name, data in result.items():
            need((folder / name).read_bytes() == data, f"Stale page: {name}")
        print("Static output matches current sources")
    else:
        folder.mkdir(exist_ok=False, parents=True)
        for name, data in result.items():
            (folder / name).write_bytes(data)
        print(f"Local preview only: {folder}")


if __name__ == "__main__":
    main()
