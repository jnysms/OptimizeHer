"""Build three style options for the Research page: research-a.html, research-b.html, research-c.html.
Uses the same data and table as tools/build_research.py. Preview only; not linked from the site.
"""
import html, json, os, sys
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from plain_shell import page

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = ["TSH", "Ferritin", "Vitamin B12", "HDL", "LDL", "Triglycerides", "Total Cholesterol", "Fasting Glucose", "HbA1c", "hsCRP", "Vitamin D"]
esc = lambda s: html.escape(str(s), quote=True)

data = json.load(open(os.path.join(ROOT, "tools", "research-log.json"), encoding="utf-8"))
rows = data["rows"]
counts = Counter(r["marker"] for r in rows)
markers = [m for m in ORDER if m in counts]
rows = sorted(rows, key=lambda r: (markers.index(r["marker"]), -int(r["date"][:4])))
N, NO, NW = len(rows), sum(r["outcome"] for r in rows), sum(r["women"] for r in rows)

def notes(r):
    n = [r["rangeType"]]
    if r["outcome"]: n.append("Linked to health outcomes")
    if r["women"]: n.append("Results for women")
    if r["age"] != "Recent (5 years or less)": n.append(r["age"])
    return n

def table():
    out = ['<div class="scroll"><table><thead><tr><th>Marker</th><th>Finding <span class="small">(tap for details)</span></th><th>Year</th><th>Link</th></tr></thead><tbody>\n']
    for r in rows:
        out.append(f'<tr><td><span class="mk">{esc(r["marker"])}</span></td><td><details><summary>{esc(r["finding"])}</summary><p class="s">{esc(r["summary"])}</p><p class="small">Population: {esc(", ".join(r["pop"]))} · {esc(" · ".join(notes(r)))}</p></details></td><td>{esc(r["date"][:4])}</td><td><a href="{esc(r["link"])}" target="_blank" rel="noopener">Source</a></td></tr>\n')
    out.append('</tbody></table></div>\n')
    return "".join(out)

PEARL = """radial-gradient(ellipse at 85% 5%, #E4D6FB 0%, transparent 50%),
            radial-gradient(ellipse at 5% 95%, #CDEFE2 0%, transparent 50%),
            linear-gradient(160deg, #F3EFFC 0%, #F7F5FA 45%, #EAF7F1 100%) fixed"""
GLASS = """background: linear-gradient(160deg, rgba(255,255,255,.92), rgba(247,244,255,.78)) padding-box,
                        linear-gradient(150deg, #FFFFFF, rgba(195,181,247,.75), rgba(143,221,196,.75)) border-box;
            border: 1px solid transparent; box-shadow: inset 0 1px 0 #fff, 0 12px 30px -14px rgba(110,82,181,.3);"""
HOLO = "linear-gradient(120deg, #FFFFFF 0%, #B9BDCB 14%, #F5F6FA 28%, #9298AA 42%, #E6DDFB 58%, #BFEEDD 74%, #A8ADBD 88%, #FFFFFF 100%)"

# ---------- A: Pearl & glass (like the FAQ) ----------
CSS_A = f"""
    <style>
        body.v {{ background: {PEARL}; }}
        body.v header {{ background: rgba(255,255,255,.6); backdrop-filter: blur(10px); }}
        body.v h1 {{ text-shadow: 0 2px 0 rgba(255,255,255,.95), 0 6px 12px rgba(110,82,181,.14); }}
        body.v h1 em {{ color: #3FBF9C; }}
        .panel {{ border-radius: 1.5rem; padding: 1.5rem; margin-top: 1.5rem; {GLASS} }}
        .pill {{ display: inline-block; padding: .3rem .85rem; border-radius: 100px; font-size: .78rem; font-weight: 500; letter-spacing: .05em; text-transform: uppercase; color: #4E3AA8; background: #F4F0FF; border: 1px solid rgba(124,111,212,.35); margin-bottom: 1rem; }}
        .mk {{ display: inline-block; padding: .15rem .6rem; border-radius: 100px; background: #EDE7FB; color: #4E3AA8; font-size: .8rem; font-weight: 500; white-space: nowrap; }}
        th {{ border-bottom-color: #7C6FD4; }} td {{ border-bottom-color: rgba(124,111,212,.18); }}
        .note {{ border-left-color: #7C6FD4; }}
        details summary {{ color: #1A1A1A; }} a {{ color: #553BB0; }}
    </style>
"""
BODY_A = f'''        <span class="pill">Research in progress</span>
        <h1>Research Log, <em>open to everyone.</em></h1>
        <p class="lead">What our monthly research has found so far, following <a href="standards.html">our standards</a>.</p>
        <p class="note"><strong>Not yet medically reviewed.</strong> Not medical advice.</p>
        <p class="small">{N} full-text findings · {NO} linked to health outcomes · {NW} with results for women · Last updated {esc(data["updated"])}</p>
        <div class="panel">
{table()}        </div>
'''

# ---------- B: Dark amethyst header band ----------
CSS_B = f"""
    <style>
        body.v {{ background: {PEARL}; }}
        body.v main {{ padding-top: 0; max-width: none; padding-left: 0; padding-right: 0; }}
        .band {{ background: linear-gradient(160deg, #241D36 0%, #15121C 60%, #10231E 100%); color: #FAFAF7; position: relative; overflow: hidden; }}
        .band::before {{ content: ''; position: absolute; width: 520px; height: 520px; top: -60%; right: -10%; border-radius: 50%; background: radial-gradient(circle, rgba(165,124,235,.4), transparent 62%); }}
        .band::after {{ content: ''; position: absolute; width: 420px; height: 420px; bottom: -70%; left: -5%; border-radius: 50%; background: radial-gradient(circle, rgba(127,227,191,.25), transparent 62%); }}
        .band .in {{ max-width: 960px; margin: 0 auto; padding: 3.5rem 1.5rem 3rem; position: relative; z-index: 1; }}
        .band h1 {{ color: #FAFAF7; }} .band h1 em {{ color: #D3BDF5; }}
        .band .lead {{ color: rgba(250,250,247,.8); }} .band a {{ color: #D3BDF5; }}
        .band .notice {{ display: inline-block; margin-top: .5rem; padding: .5rem 1rem; border-radius: 100px; background: rgba(255,255,255,.08); border: 1px solid rgba(211,189,245,.4); font-size: .9rem; }}
        .stats {{ display: flex; flex-wrap: wrap; gap: 2rem; margin-top: 1.75rem; }}
        .stats b {{ display: block; font-family: 'Fraunces', serif; font-size: 2.2rem; font-weight: 500; color: #D3BDF5; line-height: 1.1; }}
        .stats span {{ font-size: .85rem; color: rgba(250,250,247,.7); }}
        .body {{ max-width: 960px; margin: 0 auto; padding: 2.5rem 1.5rem 0; }}
        .panel {{ border-radius: 1.5rem; padding: 1.5rem; {GLASS} }}
        .mk {{ font-weight: 500; color: #553BB0; white-space: nowrap; }}
        th {{ border-bottom-color: #1A1A1A; }} a {{ color: #553BB0; }}
    </style>
"""
BODY_B = f'''        <section class="band"><div class="in">
            <h1>Research Log, <em>open to everyone.</em></h1>
            <p class="lead">What our monthly research has found so far, following <a href="standards.html">our standards</a>.</p>
            <span class="notice"><strong>Research in progress, not yet medically reviewed.</strong> Not medical advice.</span>
            <div class="stats"><div><b>{N}</b><span>full-text findings</span></div><div><b>{NO}</b><span>linked to health outcomes</span></div><div><b>{NW}</b><span>with results for women</span></div><div><b>{esc(data["updated"].split()[0][:3])} {esc(data["updated"].split()[-1])}</b><span>last updated</span></div></div>
        </div></section>
        <div class="body"><div class="panel">
{table()}        </div></div>
'''

# ---------- C: Landing-page lite ----------
CSS_C = f"""
    <style>
        body.v {{ background: {PEARL}; }}
        body.v header {{ background: rgba(255,255,255,.6); backdrop-filter: blur(10px); }}
        .pill {{ display: inline-flex; align-items: center; gap: .5rem; padding: .35rem 1rem; border-radius: 100px; font-size: .75rem; font-weight: 500; letter-spacing: .06em; text-transform: uppercase; color: #4E3AA8;
            background: linear-gradient(145deg,#fff,#F1ECFF 35%,#E2F8EF 70%,#fff) padding-box, {HOLO} border-box; border: 1.5px solid transparent; box-shadow: 0 6px 16px -6px rgba(110,82,181,.35); margin-bottom: 1.25rem; }}
        .pill::before {{ content: ''; width: 6px; height: 6px; border-radius: 50%; background: #7C6FD4; }}
        body.v h1 {{ font-size: clamp(2.4rem, 5vw, 3.6rem); text-shadow: 0 2px 0 rgba(255,255,255,.95), 0 6px 12px rgba(110,82,181,.16); }}
        body.v h1 em {{ font-style: italic; }}
        .tiles {{ display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 1rem; margin: 2rem 0 1rem; }}
        .tile {{ border-radius: 1.25rem; padding: 1.25rem; {GLASS} }}
        .tile b {{ display: block; font-family: 'Fraunces', serif; font-size: 2.6rem; font-weight: 500; line-height: 1; color: #553BB0; margin-bottom: .35rem; }}
        .tile span {{ font-size: .9rem; color: #3D3D3D; }}
        .note {{ border-left-color: #7C6FD4; }}
        .panel {{ border-radius: 1.5rem; padding: 1.5rem; margin-top: 1rem; {GLASS} }}
        .mk {{ display: inline-block; padding: .15rem .6rem; border-radius: 100px; background: #1A1A1A; color: #FAFAF7; font-size: .78rem; font-weight: 500; white-space: nowrap; }}
        th {{ border-bottom-color: #1A1A1A; }} td {{ border-bottom-color: rgba(124,111,212,.18); }} a {{ color: #553BB0; }}
        @media (max-width: 700px) {{ .tiles {{ grid-template-columns: minmax(0,1fr); }} }}
    </style>
"""
BODY_C = f'''        <span class="pill">Research in progress</span>
        <h1>The research, <em>out in the open.</em></h1>
        <p class="lead">What our monthly research has found so far, following <a href="standards.html">our standards</a>.</p>
        <div class="tiles">
            <div class="tile"><b>{N}</b><span>full-text findings</span></div>
            <div class="tile"><b>{NO}</b><span>linked to health outcomes</span></div>
            <div class="tile"><b>{NW}</b><span>with results for women</span></div>
        </div>
        <p class="note"><strong>Not yet medically reviewed.</strong> Not medical advice. Last updated {esc(data["updated"])}.</p>
        <div class="panel">
{table()}        </div>
'''

for name, css, body in [("a", CSS_A, BODY_A), ("b", CSS_B, BODY_B), ("c", CSS_C, BODY_C)]:
    open(os.path.join(ROOT, f"research-{name}.html"), "w", encoding="utf-8").write(
        page(f"Research option {name.upper()} | OptimizeHer", "research.html", body, css, "v"))
print("built research-a/b/c.html")
