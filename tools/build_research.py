"""Build research.html (plain style, table) from tools/research-log.json.

Run from the repo root:  python3 tools/build_research.py
"""
import html
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from plain_shell import page, SOFT_CSS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARKER_ORDER = ["TSH", "Ferritin", "Vitamin B12", "HDL", "LDL", "Triglycerides",
                "Total Cholesterol", "Fasting Glucose", "HbA1c", "hsCRP", "Vitamin D"]


def esc(s):
    return html.escape(str(s), quote=True)


def main():
    data = json.load(open(os.path.join(ROOT, "tools", "research-log.json"), encoding="utf-8"))
    rows = data["rows"]
    counts = Counter(r["marker"] for r in rows)
    markers = [m for m in MARKER_ORDER if m in counts] + sorted(m for m in counts if m not in MARKER_ORDER)
    n_outcome = sum(1 for r in rows if r["outcome"])
    n_women = sum(1 for r in rows if r["women"])

    def row(r):
        notes = [r["rangeType"]]
        if r["outcome"]:
            notes.append("Linked to health outcomes")
        if r["women"]:
            notes.append("Results for women")
        if r["age"] != "Recent (5 years or less)":
            notes.append(r["age"])
        return f'''                    <tr>
                        <td><span class="mk">{esc(r["marker"])}</span></td>
                        <td><details><summary>{esc(r["finding"])}</summary><p class="s">{esc(r["summary"])}</p><p class="small">Population: {esc(", ".join(r["pop"]))} · {esc(" · ".join(notes))}</p></details></td>
                        <td>{esc(r["date"][:4])}</td>
                        <td><a href="{esc(r["link"])}" target="_blank" rel="noopener">Source</a></td>
                    </tr>
'''

    ordered = sorted(rows, key=lambda r: (markers.index(r["marker"]), -int(r["date"][:4])))

    body = f'''        <span class="pill">Research in progress</span>
        <h1>Research Log, <em>Open to Everyone.</em></h1>

        <div class="panel">
            <div class="panel-intro">
                <p class="lead">What Our Monthly Research Has Found So Far, Following <a href="standards.html">Our Standards</a>:</p>
                <p class="small">Not yet medically reviewed · Not medical advice · {len(rows)} findings · Updated {esc(data["updated"])}</p>
                <p class="small">Some markers here are still being researched and may not be in the app at launch.</p>
            </div>
            <div class="scroll">
            <table>
                <thead>
                    <tr><th>Marker</th><th>Finding <span class="small">(tap for details)</span></th><th>Year</th><th>Link</th></tr>
                </thead>
                <tbody>
{"".join(row(r) for r in ordered)}                </tbody>
            </table>
            </div>
        </div>
'''
    open(os.path.join(ROOT, "research.html"), "w", encoding="utf-8").write(
        page("Research Log | OptimizeHer", "research.html", body, SOFT_CSS, "soft"))
    print(f"research.html built: {len(rows)} findings, {len(markers)} markers")


if __name__ == "__main__":
    main()
