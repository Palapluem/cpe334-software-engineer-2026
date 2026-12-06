#!/usr/bin/env python3
"""Build CPE334 Final Mock Exam (TH/EN) and Thai Solutions without leaving LaTeX debris."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

TARGETS = [
    ("exam.tex", "CPE334_Final_Mock_TH_EN"),
    ("solutions.tex", "CPE334_Final_Mock_Solutions"),
]


def find_xelatex() -> str:
    found = shutil.which("xelatex")
    if found:
        return found
    for candidate in ("/Library/TeX/texbin/xelatex", "/usr/local/texlive/2026basic/bin/universal-darwin/xelatex"):
        if os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate
    raise SystemExit("XeLaTeX is required. No fonts or packages are downloaded.")


def compile_target(xelatex: str, source: Path, tex_file: str, jobname: str, destination: Path) -> Path:
    with tempfile.TemporaryDirectory(prefix=f"cpe334-{jobname}-") as work:
        cmd = [
            xelatex,
            "-interaction=nonstopmode",
            "-halt-on-error",
            f"-jobname={jobname}",
            f"-output-directory={work}",
            tex_file,
        ]
        for _ in range(2):
            result = subprocess.run(
                cmd, cwd=source, text=True,
                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            )
            if result.returncode:
                raise SystemExit(f"Build failed for {tex_file}:\n{result.stdout[-4000:]}")
        log = (Path(work) / f"{jobname}.log").read_text(errors="replace")
        bad = re.findall(
            r"^.*(?:Overfull \\[hv]box|Missing character|undefined references).*$",
            log, flags=re.MULTILINE,
        )
        if bad:
            raise SystemExit(f"Layout/font warnings in {tex_file}:\n" + "\n".join(bad))
        destination.mkdir(parents=True, exist_ok=True)
        out = destination / f"{jobname}.pdf"
        shutil.copyfile(Path(work) / out.name, out)
        return out


def main() -> None:
    source = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=source / "output/pdf")
    args = parser.parse_args()
    destination = args.output_dir.resolve()
    xelatex = find_xelatex()
    for tex_file, jobname in TARGETS:
        out = compile_target(xelatex, source, tex_file, jobname, destination)
        print(out)


if __name__ == "__main__":
    main()
