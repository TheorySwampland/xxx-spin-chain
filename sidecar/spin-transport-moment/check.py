"""Check the two anonymous articles, the current note and the earlier Chinese note.

Requires pdfinfo, pdftotext and pdffonts (Poppler). This script neither
compiles the source nor verifies the mathematical arguments.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
from subprocess import check_output


ROOT = Path(__file__).resolve().parent
TEX = ROOT / "tex"
HAN = re.compile(r"[\u3400-\u9fff]")
DISPLAY = re.compile(r"\\begin\{(equation\*?|align\*?|gather\*?|multline\*?)\}.*?\\end\{\1\}", re.S)
EXPECTED = {
    "main:moment": "1.1",
    "main:limit": "1.3",
    "main:flow": "1.4",
    "field:mixed": "1.12",
    "field:cov": "1.13",
    "un:comparison": "12.10",
    "noise:complete": "16.4",
    "flow:regular": "17.4",
    "rap:boost": "18.7",
    "shear:time": "19.2",
    "density:theorem": "20.1",
    "density:prediction": "20.14",
    "lim:target": "21.3",
}


def require(condition, detail):
    if not condition:
        raise SystemExit(detail)


def poppler(program, *args):
    return check_output([program, *args], encoding="utf-8")


def check_source():
    """Check independent article trees and every unnumbered or numbered display."""
    records = []
    for language, other in (("en", "zh"), ("zh", "en")):
        local = {}
        for path in sorted((TEX / language).glob("*.tex")):
            content = path.read_text(encoding="utf-8")
            require(r"\ifChinese" not in content and r"\lang{" not in content
                    and rf"\input{{{other}/" not in content, f"Mixed-language source in {path}")
            if language == "en":
                require(not HAN.search(content), f"Unexpected CJK text in {path}")
            if path.stem in ("layout", "significance"):
                continue
            inputs = re.findall(r"\\input\{([^}]+)\}", content)
            order = [item.removeprefix(f"{language}/") for item in inputs]
            displays = [match[0] for match in DISPLAY.finditer(content)]
            labels = re.findall(r"\\label\{([^}]+)\}", content)
            local[path.name] = (order, displays, labels)
        records.append(local)
    en, zh = records
    require(en.keys() == zh.keys(), "Article source file sets differ")
    for name in en:
        require(en[name] == zh[name], f"Input order, displays or labels differ in {name}")
    count = sum(len(displays) for _, displays, _ in en.values())
    require(count and "flow.tex" in en and "density.tex" in en, "Missing article source")
    print(f"Articles   {count} matching displays in {len(en)} corresponding files")


def check_pdf(path):
    info = dict(line.split(":", 1) for line in poppler("pdfinfo", path).splitlines()
                if ":" in line)
    require(not info.get("Author", "").strip(), f"{path.name} has an author field")
    source = (TEX / f"{path.stem}.tex").read_text(encoding="utf-8")
    for field, macro in (("Title", "TitleText"), ("Subject", "SubjectText")):
        value = info.get(field, "").strip()
        require(value and rf"\newcommand{{\{macro}}}{{{value}}}" in source,
                f"{path.name} has an unexpected {field} field")
    fonts = poppler("pdffonts", path).splitlines()[2:]
    require(fonts and all(line.split()[-5] == "yes" for line in fonts),
            f"{path.name} has a missing or unembedded font")
    content = poppler("pdftotext", "-enc", "UTF-8", path, "-")
    require("??" not in content and "\ufffd" not in content,
            f"{path.name} has an unresolved reference or replacement character")
    require(("自旋" if path.stem.endswith("-zh") else "spin") in content,
            f"{path.name} has no extractable text in the expected language")
    if path.stem.endswith("-en"):
        require(not HAN.search(content), f"Unexpected CJK text in {path.name}")
    compact = re.sub(r"\s+", "", content)
    if path.stem.startswith("paper-"):
        for token in ("(1.12)", "(16.12)", "(17.2)", "(20.14)", "(21.3)"):
            require(token in compact, f"Missing {token} in {path.name}")
    elif path.stem == "significance-en":
        require("Theorem1.4" in compact, f"Missing field discussion in {path.name}")
    else:
        require("两点极限留下的问题" in compact, "Earlier Chinese note is missing")
    links = {line.split()[-1] for line in poppler("pdfinfo", "-url", path).splitlines()[1:]
             if line.strip()}
    require(links and all(url.startswith(("https://arxiv.org/abs/", "https://doi.org/"))
                          for url in links), f"{path.name} has a missing or unexpected link")
    print(f"{path.name}   {info['Pages'].strip()} pages, {len(links)} distinct URLs")
    return links


def check_build(stem, folder):
    log = (folder / f"{stem}.log").read_text(encoding="utf-8")
    problem = re.search(r"^.*(?:Warning:|Overfull |Underfull |Missing character:|"
                        r"^! |\.tex:\d+: |Error:|Rerun to get).*$", log, re.M)
    if problem:
        raise SystemExit(f"{stem}.log   {problem[0]}")
    require("Output written on" in log, f"{stem} has no completed log")
    aux = (folder / f"{stem}.aux").read_text(encoding="utf-8")
    labels = re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux, re.M)
    cites = re.findall(r"^\\citation\{([^}]+)\}", aux, re.M)
    refs = re.findall(r"^\\bibcite\{([^}]+)\}\{([^}]+)\}", aux, re.M)
    require(len(labels) == len(dict(labels)), f"{stem} has duplicate labels")
    require(set(",".join(cites).split(",")) - {""} == set(dict(refs)),
            f"{stem} has unresolved or unused bibliography entries")
    if stem.startswith("paper"):
        require(cites and refs, f"{stem} has no citations or references")
        numbers = dict(labels)
        for label, number in EXPECTED.items():
            require(numbers.get(label) == number, f"{stem} lacks {label} at {number}")
        print(f"{stem}   {len(labels)} labels, {len(cites)} citations, {len(refs)} references")
    return sorted(labels), cites, sorted(refs)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--build", nargs="?", type=Path, const=TEX / ".aux", metavar="DIR",
                        help="check rebuilt PDFs, logs and references in DIR (default tex/.aux)")
    args = parser.parse_args()
    check_source()
    folder = args.build or ROOT / "output" / "pdf"
    for work in ("paper", "significance"):
        pairs = []
        for language in ("en", "zh"):
            stem = f"{work}-{language}"
            links = check_pdf(folder / f"{stem}.pdf")
            record = check_build(stem, folder) if args.build else None
            pairs.append((links, record))
        if work == "paper":
            require(pairs[0] == pairs[1], "The articles differ in links, labels or references")
        # The English note is current. The Chinese note is an earlier standalone document.
    print("OK")


if __name__ == "__main__":
    main()
