"""Render the portfolio locally. GitHub Pages serves only the files in docs."""
from html import escape
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
BASE = "https://jdmccali.github.io/web-dev/"
TITLE = "Web Development & Business Systems"
INTRO = "Custom websites, full-stack applications, and integrated business platforms designed around the practical needs of modern businesses."
STUDIES = {
    "jmac": {
        "source": "JMAC-Applied-Solutions-Portfolio.md",
        "name": "JMAC Applied Solutions",
        "status": "Private release candidate",
        "summary": "A service business can take a customer from the first inquiry to a signed agreement, track the work and see what each project earned. Explore the website and private operations portal behind that process.",
        "alt": "Illustrative project dashboard on a tablet beside a phone, tape measure and floor plan",
    },
    "hearth-os": {
        "source": "Hearth-OS-Website-Portfolio.md",
        "name": "Hearth OS",
        "status": "Product website · Pre-launch review",
        "summary": "How do you explain self-hosting to a new user and a systems administrator? Explore the design of HearthOS.dev, from its guided tour to the architecture behind Telozion’s platform.",
        "alt": "Illustration of a server with a glowing Hearth OS fireplace emblem connected to three smaller units",
        "thumbnail": "hearth-os-thumb.webp",
        "thumbnail_alt": "The Hearth OS fireplace emblem illuminated on a dark server faceplate",
    },
    "civitas": {
        "source": "CIVITAS-Publishing-Platform-Portfolio.md",
        "name": "CIVITAS",
        "status": "Automated publishing & digital distribution",
        "summary": "Follow a manuscript from private editorial review to signed PDFs, verified downloads and an institutional catalog. See how a publisher can automate distribution or manage a release by hand.",
        "alt": "Illustration of a manuscript, laptop, bound editions and a tablet on a library desk",
        "thumbnail": "civitas-thumb.webp",
        "thumbnail_alt": "Illustration of a navy CIVITAS volume with a gold column and laurel beside an e-reader",
    },
}


def page(path, title, description, image, alt, content):
    prefix = "../../" if path else "./"
    url = BASE + path
    card = BASE + "assets/images/" + image + "-share.jpg"
    name = escape(title) + " | J.D. McCali"
    description = escape(description)
    kind = "article" if path else "website"
    html = f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{name}</title>
  <meta name="description" content="{description}">
  <link rel="canonical" href="{url}">
  <meta property="og:type" content="{kind}">
  <meta property="og:url" content="{url}">
  <meta property="og:title" content="{name}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{card}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{alt}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{name}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{card}">
  <meta name="twitter:image:alt" content="{alt}">
  <link rel="icon" href="{prefix}assets/images/icon.png">
  <link rel="stylesheet" href="{prefix}assets/styles/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="wrap">
  <a class="brand" href="{prefix}">JDMCCALI</a>
  <nav aria-label="Main">
    <a href="{prefix}#work">Case studies</a>
    <a href="https://jdmccali.com/portfolio">Portfolio</a>
    <a href="https://jdmccali.com/contact">Contact</a>
  </nav>
</header>
<main id="main" class="wrap">
{content}
</main>
<footer class="wrap">
  <a href="https://jdmccali.com/">© 2026 J.D. McCali</a>
  <nav aria-label="Professional links">
    <a href="https://www.linkedin.com/in/jdmccali">LinkedIn</a>
    <a href="https://github.com/jdmccali/web-dev">GitHub</a>
    <a href="#main">Back to top ↑</a>
  </nav>
</footer>
</body>
</html>
"""
    folder = DOCS / path
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "index.html").write_text(html, encoding="utf-8")


def render_study(slug, study):
    path = f"case-studies/{slug}/"
    source = (ROOT / path / study["source"]).read_text(encoding="utf-8")
    heading, subtitle, byline, body = source.split("\n\n", 3)
    title = heading.removeprefix("# ")
    renderer = markdown.Markdown(extensions=["tables", "toc", "attr_list"])
    article = renderer.convert(body.replace("../../docs/assets/", "../../assets/"))
    links = "\n".join(
        f'<a href="#{item["id"]}">{escape(item["name"])}</a>'
        for item in renderer.toc_tokens
    )
    related = "\n".join(
        f'<a href="../{key}/">{escape(other["name"])} →</a>'
        for key, other in STUDIES.items() if key != slug
    )
    content = f"""<article>
  <div class="hero">
    <div>
      <p class="label">{escape(study['status'])}</p>
      <h1>{escape(title)}</h1>
      <p class="lead">{escape(subtitle)}</p>
      <p class="byline">{escape(byline)}</p>
    </div>
    <img src="../../assets/images/{slug}.webp" width="1500" height="1000" alt="{study['alt']}">
  </div>
  <div class="reading">
    <nav aria-label="Article sections">
      <strong>In this case study</strong>
      {links}
    </nav>
    <div class="copy">
      {article}
      <nav class="related" aria-label="More case studies">
        <strong>More case studies</strong>
        {related}
        <a href="../../#work">All projects</a>
      </nav>
    </div>
  </div>
</article>"""
    page(path, title, subtitle, slug, study["alt"], content)


def render_home():
    work = []
    for slug, study in STUDIES.items():
        thumbnail = study.get("thumbnail", f"{slug}.webp")
        alt = study.get("thumbnail_alt", study["alt"])
        work.append(f"""<section class="feature" id="{slug}">
  <img src="assets/images/{thumbnail}" width="1500" height="1000" alt="{alt}">
  <div>
    <p class="label">Case study · {escape(study['status'])}</p>
    <h2>{study['name']}</h2>
    <p>{study['summary']}</p>
    <a class="button" href="case-studies/{slug}/" aria-label="Read the {study['name']} case study">Read the case study →</a>
  </div>
</section>""")
    project_links = "\n".join(
        f'<a href="#{slug}">{escape(study["name"])}</a>'
        for slug, study in STUDIES.items()
    )
    alt = "A responsive website on a laptop and phone beside a glass model of cloud servers"
    content = f"""<section class="hero">
  <div>
    <p class="label">J.D. McCali · Web developer</p>
    <h1>{escape(TITLE)}</h1>
    <p class="lead">{INTRO}</p>
    <a class="button" href="#work">Explore case studies ↓</a>
  </div>
  <img src="assets/images/portfolio.webp" width="1500" height="1000" alt="{alt}">
</section>
<div id="work">
  <nav class="project-index" aria-label="Featured projects">
    {project_links}
  </nav>
  {chr(10).join(work)}
</div>
<section class="practice">
  <div>
    <h2>What I build</h2>
    <p>I design websites and the software behind them. These projects show how a business can manage customer approvals, how a software team can explain its infrastructure and how a publisher can turn a manuscript into a verified release.</p>
  </div>
  <dl>
    <dt>Web design and branding</dt>
    <dd>Responsive sites, visual identities and accessible inquiry forms.</dd>
    <dt>Client portals and administration</dt>
    <dd>Secure accounts, project dashboards, approvals, document generation and financial records.</dd>
    <dt>Cloud systems and integration</dt>
    <dd>Server APIs, relational databases, automated notifications, private storage and encrypted backups.</dd>
    <dt>Publishing and distribution</dt>
    <dd>Document production, versioned releases, verified downloads and generated catalogs.</dd>
  </dl>
</section>
<section class="contact">
  <h2>Have a project in mind?</h2>
  <a class="button" href="https://jdmccali.com/contact">Contact J.D. McCali →</a>
</section>"""
    page("", TITLE, INTRO, "portfolio", alt, content)


if __name__ == "__main__":
    render_home()
    for key, entry in STUDIES.items():
        render_study(key, entry)
