"""Check both language pairs of anonymous PDFs and the corresponding TeX build.

Requires pdfinfo, pdftotext and pdffonts (Poppler). This script neither
compiles the source nor verifies the mathematical arguments.
"""

from argparse import ArgumentParser
from pathlib import Path
import re
from subprocess import check_output


ROOT = Path(__file__).resolve().parent
TEX = ROOT / "tex"


def require(condition, detail):
    if not condition:
        raise SystemExit(detail)


def poppler(program, *args):
    return check_output([program, *args], encoding="utf-8")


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
        require(labels and cites and refs and dict(labels).get("lim:target") == "15.3",
                f"{stem} lacks expected article labels")
        print(f"{stem}   {len(labels)} labels, {len(cites)} citations, {len(refs)} references")
    return sorted(labels), cites, sorted(refs)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true",
                        help="inspect tex/.aux PDFs, logs and cross-references after rebuilding")
    args = parser.parse_args()
    folder = TEX / ".aux" if args.build else ROOT / "output" / "pdf"
    for work in ("paper", "significance"):
        pairs = []
        for language in ("en", "zh"):
            stem = f"{work}-{language}"
            links = check_pdf(folder / f"{stem}.pdf")
            record = check_build(stem, folder) if args.build else None
            pairs.append((links, record))
        require(pairs[0] == pairs[1], f"The two versions of {work} differ in links or references")
    print("OK")


if __name__ == "__main__":
    main()
