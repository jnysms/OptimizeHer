"""Build standards.html (plain style). Run from repo root: python3 tools/build_standards.py"""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from plain_shell import page, SOFT_CSS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BODY = '''        <h1>Our Standards, <em>for Every Range.</em></h1>
        <p class="lead">How we choose the research behind every range in OptimizeHer.</p>

        <h2>What We Hold Ourselves To</h2>
        <div class="panel">
            <p><strong>Contained:</strong> every finding lives in one <a href="research.html">public research log</a>.</p>
            <p><strong>Well Researched:</strong> full-text, credible sources only.</p>
            <p><strong>Organized:</strong> each finding notes its source, date and who was studied.</p>
            <p><strong>Easy to Understand:</strong> plain language, with exact numbers and links.</p>
        </div>

        <h2>How the Research Works</h2>
        <div class="panel"><p>Every month we <strong>search</strong> trusted medical databases, <strong>verify</strong> we can read the full study, and <strong>log</strong> what we find.</p></div>

        <h2>The 5-Year Recency Standard</h2>
        <div class="panel">
            <p>We log studies from the last 5 years. Older studies stay only when newer research confirms them. Medical evidence goes out of date: one study of 100 research reviews found that half needed updating within about 5.5 years.</p>
            <p class="small">Sources: <a href="https://pubmed.ncbi.nlm.nih.gov/17638714/" target="_blank" rel="noopener">Shojania et al., 2007</a> · <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC2903478" target="_blank" rel="noopener">Cochrane</a></p>
        </div>

        <h2>Different Populations</h2>
        <div class="panel"><p>Some ranges, like Vitamin D and HbA1c, can differ by ancestry, so we keep those results separate.</p></div>
'''

open(os.path.join(ROOT, "standards.html"), "w", encoding="utf-8").write(page("Our Standards | OptimizeHer", "standards.html", BODY, SOFT_CSS, "soft"))
print("standards.html built")
