"""Build research.html from tools/research-log.json, using index.html's nav, styles and footer.

Run from the repo root:  python3 tools/build_research.py
"""
import html
import json
from collections import Counter
from datetime import date

ROOT = __file__.rsplit("/tools/", 1)[0]
MARKER_ORDER = ["TSH", "Ferritin", "Vitamin B12", "HDL", "LDL", "Triglycerides",
                "Total Cholesterol", "Fasting Glucose", "HbA1c", "hsCRP", "Vitamin D"]

def esc(s):
    return html.escape(str(s), quote=True)

def main():
    index = open(f"{ROOT}/index.html", encoding="utf-8").read()
    data = json.load(open(f"{ROOT}/tools/research-log.json", encoding="utf-8"))
    rows = data["rows"]

    top = index[:index.index("    <!-- HERO -->")]
    bottom = index[index.index("    <!-- DISCLAIMER -->"):]
    top = top.replace("<title>OptimizeHer — Your Labs. Your Truth.</title>", "<title>Research Log | OptimizeHer</title>")
    top = top.replace('<a href="research.html">', '<a href="research.html" aria-current="page">')

    css = """
    <style>
        .rs-hero { max-width: 1200px; margin: 0 auto; padding: 9rem 2.5rem 1rem; position: relative; z-index: 1; }
        .rs-hero h1 { max-width: 820px; }
        .rs-hero .hero-desc { max-width: 680px; margin-bottom: 1.5rem; }
        .rs-banner { display: inline-flex; gap: 0.6rem; align-items: flex-start; max-width: 720px; padding: 1rem 1.25rem; border-radius: 1rem;
            background: linear-gradient(160deg, #241D36, #15121C) padding-box, var(--holo) border-box; border: 1.5px solid transparent; color: #FAFAF7; font-size: 0.95rem; line-height: 1.6; }
        .rs-banner strong { color: #D3BDF5; }
        .rs-stats { display: flex; flex-wrap: wrap; gap: 0.75rem; margin-top: 1.5rem; }
        .rs-stat { padding: 0.6rem 1rem; border-radius: 100px; background: rgba(255,255,255,.75); border: 1px solid rgba(165,124,235,.3); font-size: 0.88rem; color: #3a3a3a; }
        .rs-stat b { color: #553BB0; font-family: 'Fraunces', serif; font-size: 1.1rem; margin-right: 0.25rem; }
        .rs-filters { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-bottom: 1.75rem; }
        .rs-filters button { font: 500 0.88rem 'DM Sans', sans-serif; padding: 0.55rem 1rem; min-height: 40px; border-radius: 100px; cursor: pointer;
            background: rgba(255,255,255,.85); color: #2B2B2B; border: 1px solid rgba(165,124,235,.35); }
        .rs-filters button[aria-pressed="true"] { background: #1A1A1A; color: #FAFAF7; border-color: #1A1A1A; }
        .rs-list { display: grid; gap: 1rem; }
        .rs-item h3 { font-family: 'Fraunces', serif; font-size: 1.15rem; font-weight: 500; line-height: 1.35; color: var(--ink); margin: 0.6rem 0 0.5rem; }
        .rs-item p { font-size: 0.94rem; line-height: 1.7; color: #3a3a3a; }
        .rs-meta { font-size: 0.82rem; color: var(--ink-muted); margin-top: 0.75rem; }
        .rs-meta a { color: #7C6FD4; }
        .rs-tags { display: flex; flex-wrap: wrap; gap: 0.4rem; }
        .rs-tag { font-size: 0.75rem; font-weight: 500; padding: 0.25rem 0.65rem; border-radius: 100px; background: #EDE7FB; color: #4E3AA8; }
        .rs-tag.mint { background: #DDF5EC; color: #1E6E57; }
        .rs-tag.gray { background: #ECECF0; color: #50505A; }
        .rs-tag.marker { background: #1A1A1A; color: #FAFAF7; }
        @media (max-width: 900px) { .rs-hero { padding-top: 7.5rem; } }
    </style>
"""
    top = top.replace("</head>", css + "</head>", 1)

    counts = Counter(r["marker"] for r in rows)
    markers = [m for m in MARKER_ORDER if m in counts] + sorted(m for m in counts if m not in MARKER_ORDER)
    n_outcome = sum(1 for r in rows if r["outcome"])
    n_women = sum(1 for r in rows if r["women"])

    def item(r):
        tags = [f'<span class="rs-tag marker">{esc(r["marker"])}</span>',
                f'<span class="rs-tag">{esc(r["rangeType"])}</span>']
        if r["outcome"]:
            tags.append('<span class="rs-tag mint">Linked to health outcomes</span>')
        if r["women"]:
            tags.append('<span class="rs-tag mint">Results for women</span>')
        if r["age"] != "Recent (5 years or less)":
            tags.append(f'<span class="rs-tag gray">{esc(r["age"])}</span>')
        pop = ", ".join(r["pop"])
        year = r["date"][:4]
        return f'''            <article class="dyk-card rs-item" data-marker="{esc(r["marker"])}">
                <div class="rs-tags">{"".join(tags)}</div>
                <h3>{esc(r["finding"])}</h3>
                <p>{esc(r["summary"])}</p>
                <p class="rs-meta">{esc(r["journal"])}, {esc(year)} · {esc(r["type"])} · {esc(r["country"])} · Population: {esc(pop)} · <a href="{esc(r["link"])}" target="_blank" rel="noopener">Read the source</a></p>
            </article>
'''

    def sort_key(r):
        return (markers.index(r["marker"]), -int(r["date"][:4]))

    buttons = '                <button type="button" data-filter="all" aria-pressed="true">All (' + str(len(rows)) + ')</button>\n'
    for m in markers:
        buttons += f'                <button type="button" data-filter="{esc(m)}" aria-pressed="false">{esc(m)} ({counts[m]})</button>\n'

    body = f'''    <!-- RESEARCH INTRO -->
    <section class="rs-hero">
        <div class="hero-eyebrow">Research in Progress</div>
        <h1>Our research log, <em>open for anyone to check.</em></h1>
        <p class="hero-desc">Every month, our research process checks credible international sources for new evidence on lab ranges and logs what it finds here, following <a href="standards.html" style="color:#553BB0;">our standards</a>. Each finding links to its full-text source.</p>
        <div class="rs-banner"><span aria-hidden="true">◆</span><span><strong>Research in progress, not yet medically reviewed.</strong> These findings have not yet been reviewed by a medical professional, and they are not medical advice. They are shared so you can see the work behind OptimizeHer as it happens.</span></div>
        <div class="rs-stats">
            <span class="rs-stat"><b>{len(rows)}</b>full-text findings</span>
            <span class="rs-stat"><b>{n_outcome}</b>linked to health outcomes</span>
            <span class="rs-stat"><b>{n_women}</b>with results for women</span>
            <span class="rs-stat"><b>{esc(data["updated"])}</b>last updated</span>
        </div>
    </section>

    <!-- LOG -->
    <section class="features">
        <p class="section-label">The Log</p>
        <h2 class="section-title">Every finding, <em>with its source.</em></h2>
        <div class="rs-filters" role="group" aria-label="Filter by marker">
{buttons}        </div>
        <div class="rs-list">
{"".join(item(r) for r in sorted(rows, key=sort_key))}        </div>
    </section>

    <script>
        {{
            const btns = document.querySelectorAll('.rs-filters button');
            const items = document.querySelectorAll('.rs-item');
            btns.forEach(b => b.addEventListener('click', () => {{
                btns.forEach(x => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
                const f = b.dataset.filter;
                items.forEach(it => {{ it.hidden = !(f === 'all' || it.dataset.marker === f); }});
            }}));
        }}
    </script>

'''
    open(f"{ROOT}/research.html", "w", encoding="utf-8").write(top + body + bottom)
    print(f"research.html built: {len(rows)} findings, {len(markers)} markers")

if __name__ == "__main__":
    main()
