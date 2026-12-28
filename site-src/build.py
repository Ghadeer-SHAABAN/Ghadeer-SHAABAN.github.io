"""Build the public static pages with Python's standard library."""

from html import escape
from pathlib import Path
import content as c

ROOT = Path(__file__).resolve().parent.parent


def e(value):
    return escape(str(value), quote=True)


def link(url, label, cls=""):
    new_tab = ' target="_blank" rel="noopener noreferrer"' if url.startswith(('https://', 'http://', 'mailto:')) else ''
    return f'<a class="{e(cls)}" href="{e(url)}"{new_tab}>{e(label)}</a>'


NAV = [("", "About"), ("research/", "Research & Development"),
       ("experience/", "Experience"), ("news/", "News"),
       ("achievements/", "Achievements")]


def shell(title, route, body):
    base = "../" if route else "./"
    nav = "".join(
        f'<a href="{base}{path}"' + (' aria-current="page"' if path == route else '')
        + f'>{e(label)}</a>' for path, label in NAV
    )
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Ghadeer Shaaban's work in localization, automatic control and robotics.">
  <title>{e(title)} | {e(c.NAME)}</title>
  <link rel="stylesheet" href="{base}assets/site/site.css">
  <script defer src="{base}assets/site/site.js"></script>
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="topbar">
    <div class="nav-wrap">
      <a class="brand" href="{base}" aria-label="Ghadeer Shaaban, home"><span class="monogram">GS<span>.</span></span><span class="brand-name">Ghadeer Shaaban</span></a>
      <nav aria-label="Main navigation">{nav}</nav>
      <div class="nav-links">{link(c.LINKEDIN, 'Contact', 'contact-link')}</div>
    </div>
  </header>
  <main id="main">{body}</main>
  <footer class="footer"><div class="container"><span>Ghadeer Shaaban</span><span>Localization · Control · Robotics</span></div></footer>
</body>
</html>'''


PROFILE_ICONS = {
    'scholar': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285f4" d="M1 8 12 3l11 5-11 5zM5 11v5c4 4 10 4 14 0v-5l-7 3z"/><path fill="#1967d2" d="M21 9h2v7h-2z"/></svg>',
    'orcid': '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#a6ce39"/><text x="3.5" y="16.5" fill="white" font-size="13" font-weight="700" font-family="Arial">iD</text></svg>',
    'hal': '<svg viewBox="0 0 30 24" aria-hidden="true"><text x="1" y="16" fill="#245582" font-size="15" font-weight="800" font-family="Arial">HAL</text><path d="M2 20h25" stroke="#e66a32" stroke-width="2.5"/></svg>',
    'github': '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#17212b" d="M12 .8a11.2 11.2 0 0 0-3.54 21.83c.56.1.77-.24.77-.54v-2.1c-3.13.68-3.79-1.33-3.79-1.33-.51-1.29-1.24-1.63-1.24-1.63-1.02-.7.08-.69.08-.69 1.13.08 1.72 1.16 1.72 1.16 1 1.71 2.63 1.22 3.27.93.1-.73.39-1.22.71-1.5-2.5-.29-5.13-1.25-5.13-5.56 0-1.23.44-2.23 1.16-3.02-.12-.29-.5-1.43.11-2.98 0 0 .95-.3 3.1 1.15a10.8 10.8 0 0 1 5.64 0c2.15-1.45 3.09-1.15 3.09-1.15.62 1.55.23 2.69.12 2.98a4.35 4.35 0 0 1 1.16 3.02c0 4.32-2.64 5.27-5.15 5.55.4.35.76 1.03.76 2.08v3.09c0 .3.2.65.78.54A11.2 11.2 0 0 0 12 .8z"/></svg>',
    'linkedin': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect width="24" height="24" rx="4" fill="#0a66c2"/><text x="4" y="18" fill="white" font-size="17" font-weight="700" font-family="Arial">in</text></svg>',
    'youtube': '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="1" y="4" width="22" height="16" rx="5" fill="#e62117"/><path d="m10 8 7 4-7 4z" fill="white"/></svg>',
}


def profile_directory():
    buttons = ''.join(f'<a class="profile-button" href="{e(url)}" target="_blank" rel="noopener noreferrer">{PROFILE_ICONS[icon]}<span>{e(label)}</span></a>'
                      for label, url, icon in c.PROFILES)
    return f'<div class="profile-directory"><h3>Find me online</h3><div class="profile-buttons">{buttons}</div></div>'


def news_card(item):
    date, category, title, description = item
    return f'''<article class="news-card"><div class="news-date">{e(date)}</div>
      <h3>{e(title)}</h3><p>{e(description)}</p></article>'''


def home():
    about = "".join('<p>' + e(p).replace('R&amp;D Localization Engineer', '<strong>R&amp;D Localization Engineer</strong>')
                    .replace('factor graph optimization', '<strong>factor graph optimization</strong>')
                    .replace('Kalman filtering', '<strong>Kalman filtering</strong>')
                    .replace('PhD in Automatic Control', '<strong>PhD in Automatic Control</strong>')
                    .replace('EEATS Doctoral School PhD Prize', '<strong>EEATS Doctoral School PhD Prize</strong>')
                    .replace('eight articles', '<strong>eight articles</strong>')
                    .replace('University of Ottawa', '<strong>University of Ottawa</strong>')
                    .replace('ranked first', '<strong>ranked first</strong>')
                    .replace('MIAI Excellence Scholarship', '<strong>MIAI Excellence Scholarship</strong>') + '</p>' for p in c.ABOUT)
    education = "".join(f'''<article class="education-card"><span class="eyebrow">{e(date)}</span><h3>{e(degree)}</h3>
        <p class="muted">{e(school)}</p><p>{e(detail)}</p>{link(url, 'Thesis record ↗', 'text-link') if url else ''}</article>'''
        for date, degree, school, detail, url in reversed(c.EDUCATION))
    return f'''<section class="hero"><div class="hero-inner container"><div class="hero-copy">
      <div class="eyebrow light"><span class="status-dot"></span> Toulouse, France</div>
      <h1>Ghadeer<br>Shaaban<span class="accent">.</span></h1>
      <p class="hero-role">R&D Localization Engineer <span>at TLD Robotics</span></p>
      <p class="hero-intro">Automatic control, sensor fusion and navigation for autonomous systems.</p>
      <div class="hero-actions">{link('research/', 'Explore research ↗', 'button primary')}{link('experience/', 'View experience', 'button secondary')}</div>
    </div><div class="portrait-wrap"><div class="portrait-frame"><img src="./assets/site/portrait.jpg" alt="Portrait of Ghadeer Shaaban" width="850" height="850"></div></div></div></section>
    <section class="section container about" id="about"><div class="section-label">01 / Profile</div><div><h2>About me</h2><div class="prose">{about}</div>{profile_directory()}</div></section>
    <section class="section soft"><div class="container"><div class="section-label">02 / Background</div><h2>Education</h2><div class="education-grid">{education}</div></div></section>'''


def page_intro(kicker, title, description):
    label = f'<div class="eyebrow light">{e(kicker)}</div>' if kicker else ''
    detail = f'<p>{e(description)}</p>' if description else ''
    return f'''<section class="page-intro"><div class="container">{label}
      <h1>{e(title)}<span class="accent">.</span></h1>{detail}</div></section>'''


def research():
    sections = []
    for kind, anchor in [("Journal", "journals"), ("Conference", "conferences")]:
        items = "".join(f'''<article class="publication"><div class="pub-year">{year}</div><div>
          <h3>{e(title)}</h3><p class="muted">{e(authors)}</p><p>{e(venue)}</p>
          {link('https://doi.org/' + doi, 'DOI ↗', 'text-link')}</div></article>'''
          for k, year, title, venue, authors, doi in c.PUBLICATIONS if k == kind)
        sections.append(f'<section class="section container" id="{anchor}"><div class="section-label">Publications</div><h2>{kind} articles</h2><div class="pub-list">{items}</div></section>')
    projects = "".join(f'''<article class="project-card"><div class="card-meta"><span class="tag">{e(org)}</span><time>{year}</time></div>
      <h3>{e(title)}</h3><p>{e(detail)}</p><div class="project-links">{''.join(link(url, label + ' ↗', 'text-link') for label, url in videos)}</div></article>'''
      for year, title, org, detail, videos in c.PROJECTS)
    return (page_intro('Research portfolio', 'Research & Development', 'Publications and engineering projects in estimation, navigation and control.')
        + '<div class="subnav"><div class="container">' + link('#journals', 'Journal publications') + link('#conferences', 'Conference publications') + link('#projects', 'Design & control projects') + '</div></div>'
        + '<div class="container profile-links">' + link(c.SCHOLAR, 'Google Scholar ↗', 'text-link') + link(c.ORCID, 'ORCID ↗', 'text-link') + '</div>'
        + "".join(sections) + f'<section class="section soft" id="projects"><div class="container"><div class="section-label">Engineering</div><h2>Design & control projects</h2><div class="project-grid">{projects}</div></div></section>')


def experience():
    jobs = "".join(f'''<article class="timeline-item"><div class="timeline-date">{e(date)}</div><div><h3>{e(role)}</h3>
      <p class="org">{link(url, org + ' ↗', 'text-link') if url else e(org)} <span>· {e(place)}</span></p><p>{e(detail)}</p></div></article>'''
      for date, role, org, place, detail, url in c.EXPERIENCE)
    teaching = "".join(f'''<article class="education-card"><span class="eyebrow">{e(date)}</span><h3>{e(org)}</h3>
      <p class="muted">{e(hours)}</p><p>{e(courses)}</p></article>''' for date, org, hours, courses in c.TEACHING)
    return (page_intro('Professional profile', 'Experience', 'Engineering, research and teaching across industry and academia.')
      + '<div class="subnav"><div class="container">' + link('#work', 'Work experience') + link('#teaching', 'Teaching') + '</div></div>'
      + f'<section class="section container" id="work"><div class="section-label">Career</div><h2>Work experience</h2><div class="timeline">{jobs}</div></section>'
      + f'<section class="section soft" id="teaching"><div class="container"><h2>Teaching & supervision</h2><p class="section-lead">124.34 certified tutorial-equivalent hours at Grenoble INP and UGA PhITEM.</p><div class="education-grid">{teaching}</div></div></section>')


def news():
    return (page_intro('', 'News', '')
      + '<section class="section container"><div class="news-grid">' + ''.join(news_card(n) for n in c.NEWS) + '</div></section>')


def achievements():
    cards = "".join(f'''<article class="certificate-card"><a class="certificate-image" href="../assets/site/certificates/{e(file)}" aria-label="Open {e(title)} certificate">
      <img src="../assets/site/certificates/previews/{e(preview)}" alt="Preview of {e(title)} certificate" loading="lazy"></a>
      <div class="certificate-copy"><span class="eyebrow">{e(date)}</span><h3>{e(title)}</h3><p>{e(detail)}</p>
      {link('../assets/site/certificates/' + file, 'Open certificate ↗', 'text-link')}</div></article>'''
      for date, title, detail, file, preview in c.CERTIFICATES)
    records = ''.join(f'''<article class="record"><div class="record-date">{e(date)}</div><div><h3>{e(title)}</h3><p class="muted">{e(org)}</p><p>{e(detail)}</p></div></article>'''
                      for date, title, org, detail in c.ACADEMIC_RECORDS)
    grants = ''.join(f'''<article class="record"><div class="record-date">{e(date)}</div><div><h3>{e(title)}</h3><p>{e(detail)}</p>{link(url, 'Program details ↗', 'text-link')}</div></article>'''
                     for date, title, detail, url in c.GRANTS)
    competitions = ''.join(f'''<article class="competition"><h3>{e(title)}</h3><p>{e(detail)}</p><div class="project-links">{''.join(link(url, label + ' ↗', 'text-link') for label, url in links)}</div></article>'''
                           for title, detail, links in c.COMPETITIONS)
    return (page_intro('', 'Achievements & Awards', '')
      + f'''<section class="section container"><h2>Academic records</h2><div class="record-list">{records}</div></section>
      <section class="section soft"><div class="container"><h2>Grants</h2><div class="record-list">{grants}</div></div></section>
      <section class="section container"><div class="competition-list">{competitions}</div></section>
      <section class="section soft"><div class="container"><div class="section-heading"><h2>Certificates</h2>
      <div class="gallery-controls"><button type="button" data-scroll="-1" aria-label="Previous certificates">←</button><button type="button" data-scroll="1" aria-label="Next certificates">→</button></div></div>
      <div class="gallery" tabindex="0" aria-label="Certificate gallery">{cards}</div></div></section>''')


def main():
    pages = [("", "About", home()), ("research/", "Research & Development", research()),
             ("experience/", "Experience", experience()), ("news/", "News", news()),
             ("achievements/", "Achievements", achievements())]
    for route, title, body in pages:
        output = ROOT / route / 'index.html'
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(shell(title, route, body), encoding='utf-8')
        print(output.relative_to(ROOT))
    # Keep common links from the previous website working.
    redirects = {
        'about': '../', 'publications': '../research/#journals',
        'projects': '../research/#projects', 'portfolio': '../research/#projects',
        'teaching': '../experience/#teaching', 'cv': '../experience/',
        'resume': '../experience/',
    }
    for route, destination in redirects.items():
        output = ROOT / route / 'index.html'
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta http-equiv="refresh" content="0; url={e(destination)}"><title>Page moved</title>
</head><body><p>This page has moved. <a href="{e(destination)}">Continue to the new page</a>.</p></body></html>''', encoding='utf-8')
    (ROOT / 'about.html').write_text('''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta http-equiv="refresh" content="0; url=./"><title>Page moved</title></head>
<body><p><a href="./">Continue to the homepage</a>.</p></body></html>''', encoding='utf-8')


if __name__ == '__main__':
    main()
