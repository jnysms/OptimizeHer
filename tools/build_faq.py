"""Build faq.html. Run from repo root: python3 tools/build_faq.py"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from plain_shell import page

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

GROUPS = [
    ("About OptimizeHer", [
        ("What is OptimizeHer?", 'An app that compares your lab results to standard ranges and to research-based optimal ranges, side by side, with the source for every range.'),
        ("Is this medical advice?", "No. It's an educational tool to help you understand your results and ask better questions. It doesn't diagnose or treat anything."),
        ("Who is it for?", "Adult women who've been told their labs are \"normal\" but still don't feel well, or who simply want to understand their results better."),
        ("When will it be available?", "It's coming soon to iOS and Android. We're finishing medical and technical reviews first, so it's right before launch."),
    ]),
    ("Using It", [
        ("Which lab tests does it cover?", "It starts with TSH, ferritin, vitamin B12 and HDL cholesterol, with more markers added as the research meets our standards."),
        ("Why only a few markers right now?", "We only include a marker when the research behind it is strong enough. We'd rather start small than guess."),
        ("Can I use results from any lab?", "Yes. You type in the results you already have, from any lab."),
        ("Do I need to order a special test?", "No. OptimizeHer works with the labs your doctor already ordered."),
        ("How much will it cost?", "One flat price, with full access to everything. No tiers or subscriptions."),
    ]),
    ("The Research", [
        ("Where do the \"optimal\" ranges come from?", 'From published research and international guidelines, with every source listed. See <a href="standards.html">Our Standards</a> and our <a href="research.html">research log</a>.'),
        ("Do the ranges account for differences between women?", "Some markers, like vitamin D and HbA1c, can differ by ancestry. We track that research separately and are working on how to show it."),
        ("What should I do if my results fall outside a range?", "Bring them to your healthcare provider. OptimizeHer is meant to start that conversation, not replace it."),
    ]),
]

EXTRA_CSS = """
    <style>
        body.faq { background:
            radial-gradient(ellipse at 85% 5%, #E4D6FB 0%, transparent 50%),
            radial-gradient(ellipse at 5% 95%, #CDEFE2 0%, transparent 50%),
            linear-gradient(160deg, #F3EFFC 0%, #F7F5FA 45%, #EAF7F1 100%) fixed; }
        body.faq header { background: rgba(255,255,255,.6); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); }
        body.faq main { max-width: 820px; }
        body.faq h1 { text-shadow: 0 2px 0 rgba(255,255,255,.95), 0 6px 12px rgba(110,82,181,.14); }
        body.faq h2 { font-size: 1.3rem; margin: 2.5rem 0 0.9rem; color: #553BB0; }
        .faq-item { margin-bottom: 0.75rem; border-radius: 1rem;
            background: linear-gradient(160deg, rgba(255,255,255,.92), rgba(247,244,255,.78)) padding-box,
                        linear-gradient(150deg, #FFFFFF, rgba(195,181,247,.75), rgba(143,221,196,.75)) border-box;
            border: 1px solid transparent;
            box-shadow: inset 0 1px 0 #fff, 0 8px 20px -10px rgba(110,82,181,.28); }
        .faq-item summary { list-style: none; cursor: pointer; padding: 1.05rem 3rem 1.05rem 1.25rem; position: relative; font-weight: 500; font-size: 1.02rem; min-height: 44px; }
        .faq-item summary::-webkit-details-marker { display: none; }
        .faq-item summary::after { content: '+'; position: absolute; right: 1.25rem; top: 50%; transform: translateY(-50%); font-family: 'Fraunces', serif; font-size: 1.5rem; color: #7C6FD4; transition: transform .2s ease; }
        .faq-item[open] summary::after { transform: translateY(-50%) rotate(45deg); }
        .faq-item summary:focus-visible { outline: 2px solid #7C6FD4; outline-offset: 2px; border-radius: 1rem; }
        .faq-item .a { padding: 0 1.25rem 1.15rem; color: #3D3D3D; }
        .faq-item .a p { margin: 0; }
        .faq-item .a a { color: #553BB0; }
        .faq-contact { margin-top: 2.5rem; }
        @media (prefers-reduced-motion: reduce) { .faq-item summary::after { transition: none; } }
    </style>
"""

def build():
    parts = ['        <h1>Frequently Asked Questions</h1>\n',
             '        <p class="lead">Tap a question to see the answer.</p>\n']
    for title, qs in GROUPS:
        parts.append(f'\n        <h2>{html.escape(title)}</h2>\n')
        for q, a in qs:
            parts.append(f'        <details class="faq-item" name="faq"><summary>{html.escape(q)}</summary><div class="a"><p>{a}</p></div></details>\n')
    parts.append('\n        <p class="faq-contact">Have a question that isn\'t here? <a href="index.html#contact" style="color:#553BB0;">Get in touch</a>.</p>\n')
    parts.append('''        <script>
            {
                const items = document.querySelectorAll('.faq-item');
                items.forEach(d => d.addEventListener('toggle', () => {
                    if (d.open) items.forEach(o => { if (o !== d) o.open = false; });
                }));
            }
        </script>
''')
    open(os.path.join(ROOT, "faq.html"), "w", encoding="utf-8").write(
        page("FAQ | OptimizeHer", "faq.html", "".join(parts), EXTRA_CSS, "faq"))
    print("faq.html built")

if __name__ == "__main__":
    build()
