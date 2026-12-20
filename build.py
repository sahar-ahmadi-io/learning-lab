"""Build the static site into _site/.

Each notebook in apps/ is exported to a self-contained web app that runs
Python in the browser (via Pyodide/WebAssembly), and an index page is
generated from topics.json.

Usage:  python build.py
Preview: python -m http.server -d _site 8000   (then open http://localhost:8000)
"""

import html
import json
import shutil
import subprocess
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "_site"
SITE_TITLE = "Learning Lab"
SITE_SUBTITLE = "Interactive notes: one small simulation for every concept I learn."


def export_notebook(name: str) -> None:
    src = ROOT / "apps" / name
    dest = OUT / "apps" / src.stem
    print(f"exporting {src.name} -> {dest.relative_to(ROOT)}")
    subprocess.run(
        ["marimo", "export", "html-wasm", str(src), "-o", str(dest), "--mode", "run", "--no-show-code"],
        check=True,
    )


def build_index(topics: list[dict]) -> None:
    by_area = defaultdict(list)
    for t in topics:
        by_area[t["area"]].append(t)

    sections = []
    for area, items in by_area.items():
        cards = "\n".join(
            f"""      <a class="card" href="apps/{Path(t['file']).stem}/">
        <h3>{html.escape(t['title'])}</h3>
        <p>{html.escape(t['description'])}</p>
      </a>"""
            for t in items
        )
        sections.append(f"""  <section>
    <h2>{html.escape(area)}</h2>
    <div class="grid">
{cards}
    </div>
  </section>""")

    template = (ROOT / "templates" / "index.html").read_text()
    page = (
        template.replace("{{TITLE}}", html.escape(SITE_TITLE))
        .replace("{{SUBTITLE}}", html.escape(SITE_SUBTITLE))
        .replace("{{SECTIONS}}", "\n".join(sections))
    )
    (OUT / "index.html").write_text(page)


def main() -> None:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    topics = json.loads((ROOT / "topics.json").read_text())
    for t in topics:
        export_notebook(t["file"])
    build_index(topics)
    (OUT / ".nojekyll").touch()  # tell GitHub Pages to serve files as-is
    print(f"done: {OUT}")


if __name__ == "__main__":
    main()
