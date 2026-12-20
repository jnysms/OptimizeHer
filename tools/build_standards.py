"""Build standards.html (plain style). Run from repo root: python3 tools/build_standards.py"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from plain_shell import page

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BODY = '''        <h1>Our Standards</h1>
        <p class="lead">The research doesn't stop at launch. Every month, a research process checks credible international sources for new evidence on the lab ranges behind OptimizeHer, and logs what it finds in our <a href="research.html">public research log</a>.</p>

        <h2>What we hold ourselves to</h2>
        <h3>Contained</h3>
        <p>All research lives in one place. Every finding is logged in a single <a href="research.html">public research log</a>, and every month gets its own summary.</p>
        <h3>Well Researched</h3>
        <p>We only log sources we can read in full: peer-reviewed studies, government health agencies, and professional medical organizations. Studies older than 5 years are kept only when newer research confirms them. When studies disagree, we say so.</p>
        <h3>Organized</h3>
        <p>Each finding records the marker, the source, where and when it was published, who was studied, and what range it found. Results that differ by ethnicity are kept separate.</p>
        <h3>Easy to Understand</h3>
        <p>Findings are written in plain language, and technical terms are explained. Exact numbers, units, and source links are always included, so anyone can check the work.</p>

        <h2>How the research works</h2>
        <ol>
            <li><strong>Search.</strong> PubMed Central, Europe PMC, Cochrane, lab medicine bodies, and international guideline organizations.</li>
            <li><strong>Verify.</strong> Full text only. Anything behind a paywall or available only as an abstract is skipped.</li>
            <li><strong>Log.</strong> Every finding is cited with its source, country, date, and population studied.</li>
        </ol>

        <h2>Why we use a 5-year standard</h2>
        <p>Sources are logged if they were published within the last 5 years. Older studies are kept only when a recent study confirms them. Medical evidence goes out of date: one study of 100 systematic reviews found that new evidence signaled a need for updating after a median of 5.5 years, with heart-related topics going out of date faster. Cochrane recommends updating its systematic reviews every 2 years.</p>
        <p class="small">Sources: <a href="https://pubmed.ncbi.nlm.nih.gov/17638714/" target="_blank" rel="noopener">Shojania et al., Annals of Internal Medicine, 2007</a> · <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC2903478" target="_blank" rel="noopener">Cochrane updating guidance (PMC2903478)</a></p>

        <h2>Population-specific ranges</h2>
        <p>Some markers, like Vitamin D and HbA1c, can differ by ancestry or ethnicity. Findings for these markers are kept separate by the population studied, since one range may not apply to everyone.</p>
'''

open(os.path.join(ROOT, "standards.html"), "w", encoding="utf-8").write(page("Our Standards | OptimizeHer", "standards.html", BODY))
print("standards.html built")
