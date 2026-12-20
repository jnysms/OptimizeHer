"""Shared minimal page shell for OptimizeHer's secondary pages (Our Standards, Research)."""

FONTS = '<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;1,9..144,400&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet" />'

CSS = """
    <style>
        *, *::before, *::after { box-sizing: border-box; }
        body { margin: 0; background: #FFFFFF; color: #1A1A1A; font: 400 17px/1.7 'DM Sans', sans-serif; }
        a { color: #1A1A1A; }
        header { border-bottom: 1.5px solid #1A1A1A; }
        .bar { max-width: 960px; margin: 0 auto; padding: 1.1rem 1.5rem; display: flex; justify-content: space-between; align-items: center; gap: 1rem; flex-wrap: wrap; }
        .logo { font-family: 'Fraunces', serif; font-size: 1.35rem; text-decoration: none; letter-spacing: -0.02em; }
        .logo .m { color: #28C490; } .logo .h { color: #7C6FD4; }
        .bar nav { display: flex; gap: 1.5rem; font-size: 0.95rem; }
        .bar nav a { text-decoration: none; padding: 0.3rem 0; }
        .bar nav a[aria-current="page"], .bar nav a:hover { text-decoration: underline; text-underline-offset: 5px; }
        main { max-width: 960px; margin: 0 auto; padding: 3rem 1.5rem 4rem; }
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
        footer { border-top: 1px solid #DADADA; }
        footer .bar { font-size: 0.85rem; color: #6B6B6B; }
        footer p { margin: 0; max-width: none; }
    </style>
"""

def header(current):
    def link(href, label):
        cur = ' aria-current="page"' if href == current else ''
        return f'<a href="{href}"{cur}>{label}</a>'
    return f'''    <header>
        <div class="bar">
            <a class="logo" href="index.html"><span class="m">Optimize</span><span class="h">Her</span></a>
            <nav aria-label="Main">{link("index.html", "Home")}{link("research.html", "Research")}{link("standards.html", "Our Standards")}{link("faq.html", "FAQ")}</nav>
        </div>
    </header>
'''

FOOTER = '''    <footer>
        <div class="bar">
            <p>OptimizeHer is an educational tool designed to provide general health information. It is not intended to be a substitute for professional medical advice, diagnosis, or treatment, and using it does not create a doctor-patient relationship. Always consult a qualified healthcare provider with questions about your health. Do not disregard professional medical advice or delay seeking it based on information from this app or website. If you think you may be having a medical emergency, call 911 or your local emergency number immediately.</p>
            <p>© 2026 OptimizeHer LLC · All rights reserved</p>
        </div>
    </footer>
'''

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
