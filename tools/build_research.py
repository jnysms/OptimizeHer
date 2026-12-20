"""Build research.html (plain style, table) from tools/research-log.json.

Run from the repo root:  python3 tools/build_research.py
"""
import html
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from plain_shell import page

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
                        <td>{esc(r["marker"])}</td>
                        <td><span class="t">{esc(r["finding"])}</span><span class="s">{esc(r["summary"])}</span></td>
                        <td>{esc(", ".join(r["pop"]))}</td>
                        <td>{"<br>".join(esc(n) for n in notes)}</td>
                        <td>{esc(r["journal"])}, {esc(r["date"][:4])}<br><a href="{esc(r["link"])}" target="_blank" rel="noopener">Read the source</a></td>
                    </tr>
'''

    ordered = sorted(rows, key=lambda r: (markers.index(r["marker"]), -int(r["date"][:4])))

    body = f'''        <h1>Research Log</h1>
        <p class="lead">Every month, our research process checks credible international sources for new evidence on lab ranges and logs what it finds here, following <a href="standards.html">our standards</a>. Each finding links to its full-text source.</p>
        <p class="note"><strong>Research in progress, not yet medically reviewed.</strong> These findings have not yet been reviewed by a medical professional, and they are not medical advice. They are shared so you can see the work behind OptimizeHer as it happens.</p>
        <p class="small">{len(rows)} full-text findings · {n_outcome} linked to health outcomes · {n_women} with results for women · Last updated {esc(data["updated"])}</p>

        <h2>All findings</h2>
        <div class="scroll">
            <table>
                <thead>
                    <tr><th>Marker</th><th>Finding</th><th>Population</th><th>Type</th><th>Source</th></tr>
                </thead>
                <tbody>
{"".join(row(r) for r in ordered)}                </tbody>
            </table>
        </div>
'''
    open(os.path.join(ROOT, "research.html"), "w", encoding="utf-8").write(
        page("Research Log | OptimizeHer", "research.html", body))
    print(f"research.html built: {len(rows)} findings, {len(markers)} markers")


if __name__ == "__main__":
    main()
