"""Shared minimal page shell for OptimizeHer's secondary pages (Our Standards, Research)."""

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;1,9..144,400&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet" />'

CSS = """
    <style>
        *, *::before, *::after { box-sizing: border-box; }
        body { margin: 0; background: #FFFFFF; color: #1A1A1A; font: 400 17px/1.7 'DM Sans', sans-serif; }
        a { color: #1A1A1A; }
        header { border-bottom: 1.5px solid #1A1A1A; }
        .bar { max-width: none; margin: 0; padding: 1.25rem 2.5rem; display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap; }
        .logo { display: flex; align-items: center; font-family: 'Fraunces', serif; font-size: 1.4rem; font-weight: 400; line-height: 1; text-decoration: none; letter-spacing: -0.03em; }
        .logo .lo { position: relative; display: inline-block; line-height: 1; }
        .logo .lo .m { display: block; }
        .logo .lo svg { position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; }
        .logo .m { color: #28C490; } .logo .h { color: #7C6FD4; }
        .bar nav { display: flex; gap: 1.75rem; align-items: center; }
        header .bar nav a { font-family: 'DM Sans', sans-serif; font-size: 0.95rem; font-weight: 500; color: #1A1A1A; text-decoration: none;
            padding: 0.4rem 0; border-bottom: 1.5px solid transparent; transition: border-color 0.2s ease, color 0.2s ease; }
        header .bar nav a:hover, header .bar nav a[aria-current="page"] { border-bottom-color: #7C6FD4; color: #553BB0; text-decoration: none; }
        @media (max-width: 600px) { .bar nav { gap: 1.1rem; } header .bar nav a { font-size: 0.88rem; } }
        main { max-width: 1200px; margin: 0 auto; padding: 3.5rem 2.5rem 4rem; }
        @media (max-width: 600px) { .bar { padding: 1rem 1.25rem; } main { padding: 2.5rem 1.25rem 3rem; } }
        h1 { font-family: 'Fraunces', serif; font-weight: 400; font-size: clamp(2rem, 4vw, 2.75rem); line-height: 1.15; letter-spacing: -0.02em; margin: 0 0 1rem; }
        h2 { font-family: 'Fraunces', serif; font-weight: 400; font-size: 1.6rem; line-height: 1.25; margin: 3rem 0 1rem; }
        h3 { font-family: 'Fraunces', serif; font-weight: 500; font-size: 1.2rem; margin: 1.75rem 0 0.35rem; }
        p { margin: 0 0 1rem; max-width: 70ch; }
        .lead { font-size: 1.1rem; color: #3D3D3D; }
        .note { border-left: 3px solid #1A1A1A; padding: 0.25rem 0 0.25rem 1rem; margin: 1.5rem 0; }
        .small { font-size: 0.85rem; color: #6B6B6B; }
        ol { padding-left: 1.25rem; } li { margin-bottom: 0.5rem; }
        .scroll { overflow-x: auto; margin-top: 1rem; }
        table { width: 100%; border-collapse: collapse; font-size: 0.92rem; min-width: 520px; }
        th, td { text-align: left; vertical-align: top; padding: 0.85rem 0.75rem; border-bottom: 1px solid #DADADA; }
        th { font-weight: 700; border-bottom: 1.5px solid #1A1A1A; white-space: nowrap; }
        td .t { font-weight: 500; display: block; margin-bottom: 0.3rem; }
        td .s { color: #3D3D3D; margin: 0.6rem 0 0.4rem; }
        details summary { cursor: pointer; font-weight: 500; }
        details p { max-width: 60ch; }
        @media (max-width: 640px) {
            table { min-width: 0; }
            thead { display: none; }
            table, tbody, tr, td { display: block; width: 100%; }
            tr { display: grid; grid-template-columns: auto 1fr auto; column-gap: .75rem; align-items: center; padding: .9rem 0; border-bottom: 1px solid rgba(124,111,212,.18); }
            td { border: 0; padding: 0; }
            td:nth-child(2) { grid-column: 1 / -1; grid-row: 2; margin-top: .55rem; }
            td:nth-child(3) { justify-self: end; color: #6B6B6B; font-size: .85rem; }
            td:nth-child(4) { grid-row: 1; grid-column: 3; }
            td:nth-child(3) { grid-row: 1; grid-column: 2; }
        }
        .disclaimer { max-width: 800px; margin: 0 auto; padding: 0 2.5rem 4rem; text-align: center; }
        .disclaimer p { font-size: 0.78rem; line-height: 1.6; color: #6B6B6B; font-weight: 300; max-width: none; margin: 0; }
        footer { border-top: 1px solid transparent; border-image: linear-gradient(120deg, #FFFFFF 0%, #B9BDCB 14%, #F5F6FA 28%, #9298AA 42%, #E6DDFB 58%, #BFEEDD 74%, #A8ADBD 88%, #FFFFFF 100%) 1;
            padding: 2rem 2.5rem; display: flex; justify-content: space-between; align-items: center; }
        footer p { font-size: 0.78rem; line-height: 1.45; color: #6B6B6B; font-weight: 300; margin: 0; max-width: none; }
        .footer-right { text-align: right; }
        .footer-note { font-family: 'Fraunces', serif; font-style: italic; font-size: 0.95rem !important; color: #3D3D3D !important; margin-bottom: 0.3rem !important; }
        @media (max-width: 768px) { footer { flex-direction: column; gap: 0.5rem; text-align: center; } .footer-right { text-align: center; } }
    </style>
"""

def header(current):
    def link(href, label):
        cur = ' aria-current="page"' if href == current else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''    <header>
        <div class="bar">
            <a class="logo" href="index.html" aria-label="OptimizeHer home"><span class="lo"><span class="m">O</span><svg viewBox="0 0 60 70" preserveAspectRatio="none" fill="none" aria-hidden="true"><line x1="15" y1="50%" x2="47" y2="50%" stroke="#4DD9A0" stroke-width="4" stroke-linecap="round" /><circle cx="34" cy="50%" r="6" fill="#28C490" /></svg></span><span class="m">ptimize</span><span class="h">Her</span></a>
            <nav aria-label="Main">{link("index.html", "Home")}{link("about.html", "About")}{link("research.html", "Research")}{link("standards.html", "Our Standards")}{link("faq.html", "FAQ")}</nav>
        </div>
    </header>
'''

def _home_footer():
    """Disclaimer + footer copied straight from index.html, so every page's footer matches the home page."""
    import os
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    idx = open(os.path.join(root, "index.html"), encoding="utf-8").read()
    start = idx.index("    <!-- DISCLAIMER -->")
    end = idx.index("</footer>", start) + len("</footer>")
    return idx[start:end] + "\n"

FOOTER = _home_footer()

def page(title, current, body, extra_css="", body_class=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{title}</title>
    <link rel="icon" href="favicon-32x32.png" />
    {FONTS}
{CSS}{extra_css}</head>
<body class="{body_class}">
{header(current)}    <main>
{body}    </main>
{FOOTER}</body>
</html>
'''


# Soft "FAQ-style" look shared by the secondary pages: pearl background, glass panels, purple section headings.
SOFT_CSS = """
    <style>
        body.soft { background:
            radial-gradient(ellipse at 85% 5%, #E4D6FB 0%, transparent 50%),
            radial-gradient(ellipse at 5% 95%, #CDEFE2 0%, transparent 50%),
            linear-gradient(160deg, #F3EFFC 0%, #F7F5FA 45%, #EAF7F1 100%) fixed; }
        body.soft header { background: rgba(255,255,255,.6); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); }
        body.soft h1 { text-shadow: 0 2px 0 rgba(255,255,255,.95), 0 6px 12px rgba(110,82,181,.14); }
        body.soft h1 em { color: #3FBF9C; }
        body.soft h2 { font-size: 1.3rem; margin: 2.25rem 0 0.9rem; color: #553BB0; }
        body.soft a { color: #553BB0; }
        .panel { border-radius: 1.25rem; padding: 1.25rem 1.5rem; margin-bottom: 0.9rem;
            background: linear-gradient(160deg, rgba(255,255,255,.92), rgba(247,244,255,.78)) padding-box,
                        linear-gradient(150deg, #FFFFFF, rgba(195,181,247,.75), rgba(143,221,196,.75)) border-box;
            border: 1px solid transparent; box-shadow: inset 0 1px 0 #fff, 0 8px 20px -10px rgba(110,82,181,.28); }
        .panel p:last-child { margin-bottom: 0; }
        .panel-intro { text-align: center; padding: 0.5rem 0 1rem; border-bottom: 1px solid rgba(124,111,212,.18); margin-bottom: 0.5rem; }
        .panel-intro p { margin-left: auto; margin-right: auto; }
        .panel-intro .lead { margin-bottom: 0.5rem; font-size: 1.3rem; color: #1A1A1A; }
        .panel-intro .intro-sub { color: #3D3D3D; margin-bottom: 0; }
        .pill { display: inline-flex; align-items: center; gap: .5rem; padding: .35rem 1rem; border-radius: 100px; font-size: .78rem; font-weight: 500;
            letter-spacing: .06em; text-transform: uppercase; color: #4E3AA8; margin-bottom: 1rem;
            background: linear-gradient(145deg, #FFFFFF 0%, #F1ECFF 35%, #E2F8EF 70%, #FFFFFF 100%) padding-box,
                        linear-gradient(120deg, #FFFFFF 0%, #B9BDCB 14%, #F5F6FA 28%, #9298AA 42%, #E6DDFB 58%, #BFEEDD 74%, #A8ADBD 88%, #FFFFFF 100%) border-box;
            border: 1.5px solid transparent;
            box-shadow: inset 0 1px 0 rgba(255,255,255,.95), 0 6px 16px -6px rgba(110,82,181,.35); }
        .pill::before { content: ''; width: 7px; height: 7px; border-radius: 50%; background: #7C6FD4; box-shadow: 0 0 6px rgba(165,124,235,.7); }
        .mk { display: inline-block; padding: .15rem .6rem; border-radius: 100px; background: #EDE7FB; color: #4E3AA8; font-size: .8rem; font-weight: 500; white-space: nowrap; }
        body.soft .note { border-left-color: #7C6FD4; }
        body.soft th { border-bottom-color: #7C6FD4; }
        body.soft td { border-bottom-color: rgba(124,111,212,.18); }
    </style>
"""
