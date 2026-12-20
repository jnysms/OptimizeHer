"""Build about.html. Run from repo root: python3 tools/build_about.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from plain_shell import page, SOFT_CSS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BODY = '''        <h1>About OptimizeHer, <em>and Why It Exists.</em></h1>

        <h2>Why OptimizeHer Exists</h2>
        <div class="panel">
            <p>Too often, a "normal" lab result is where the conversation with a doctor ends. But "normal" on a lab report usually just means your number falls where most people's do. It doesn't mean it's where your body works best.</p>
            <p>Research shows how big that gap can be. A 2023 study of more than 134,000 adults in <em>The Lancet Diabetes &amp; Endocrinology</em> found that the thyroid (TSH) levels linked to the lowest risk of heart disease and death fall in a much tighter band than the standard range most labs use. OptimizeHer puts research like this to use, so women can see their results side by side with the standard range and the optimal range, and bring clear, sourced information to their next appointment.</p>
        </div>

        <h2>The Story Behind It</h2>
        <div class="panel">
            <p>I've needed a high level of care and relied on health services since I was born, and I've managed my own health since I was a teenager. Along the way, I've seen huge gaps in the care patients receive, especially women. One of the biggest is being told your labs look fine while you're still living with symptoms that affect your life.</p>
            <p>Alongside my own experience, I earned a bachelor's degree in health studies and went on to work in healthcare. In roles like case management, utilization management, and care coordination, I saw patients fall through the cracks the same way I have. I see the same story in online forums and in conversations with other women, and that's what motivates me to build OptimizeHer.</p>
            <p class="sig">Founder of OptimizeHer</p>
        </div>

        <h2>What Makes It Different</h2>
        <div class="panel">
            <p>Other tools compare lab results to optimal ranges, but the ones I've found are built around longevity or functional medicine, or require buying the company's own blood test. OptimizeHer works with the labs you already have, and every range is tied to a published source.</p>
            <p>Most of all, it's built for the woman who has been told she's fine for years, not for someone fine-tuning health she already has.</p>
        </div>

        <h2>Where We Are Now</h2>
        <div class="panel">
            <p>OptimizeHer LLC is a registered business in Washington State, and the core app screens are built. A monthly research process logs new evidence on lab ranges, which you can see on our <a href="research.html">Research page</a>.</p>
            <p>Before launch, every range, citation, and explanation will be reviewed by a medical professional, and the app will go through a professional code audit. I want it to be trustworthy and correct the first time.</p>
            <p>Looking further ahead, OptimizeHer will grow to cover conditions women are often dismissed for, like perimenopause, Hashimoto's, POTS, and MCAS.</p>
        </div>

        <p class="about-contact">Want to reach out? <a href="index.html#contact">Get in touch</a>.</p>
'''

EXTRA = SOFT_CSS + """
    <style>
        .sig { font-family: 'Fraunces', serif; font-style: italic; color: #553BB0; }
        .about-contact { margin-top: 2rem; }
    </style>
"""

open(os.path.join(ROOT, "about.html"), "w", encoding="utf-8").write(page("About | OptimizeHer", "about.html", BODY, EXTRA, "soft"))
print("about.html built")
