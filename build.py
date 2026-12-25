#!/usr/bin/env python3
"""Render the school site as standalone HTML pages."""
import json
import os
import shutil
from html import escape as e
from pathlib import Path
from content import *

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"
ORIGIN = os.environ.get("SITE_ORIGIN", "https://champions-bte-v2.pages.dev").rstrip("/")
NAV = [
    
    ("Our School", "/about/", [("Our story", "/history/"), ("Vision, mission & values", "/values/"), ("Leadership & faculty", "/faculty/")]),
    ("Academics", "/program/", [(p["name"], route) for route, p in PROGRAMS.items()]),
    
    ("Admissions", "/admissions/", [("Application process", "/admissions/"), ("Requirements", "/requirements/"), ("Online enrollment", "/pre-register/")]),
    ("School Life", "/school-life/", [("News & events", "/news/")]),
    ("Contact", "/contact/", []),
]
PAGES = {}
PHOTO_LIBRARY = json.loads((ROOT / "photo-library.json").read_text(encoding="utf-8"))
FORM_LINK = FORM.replace("&embed=1", "")

def contact_admissions():
    return f'<a class="button outline contact-admissions" href="mailto:{e(EMAIL)}">Contact Admissions</a>'

def link(label, href, css=""):
    if href == "mailto:" + EMAIL and label in ("Ask Admissions", "Contact Admissions", "Ask about next steps"):
        return contact_admissions()
    return f'<a class="{e(css)}" href="{e(href)}">{e(label)}</a>'

def button(label, href, css=""):
    if href == "mailto:" + EMAIL and label in ("Ask Admissions", "Contact Admissions"):
        return contact_admissions()
    return link(label, href, f"button {css}" + (" enroll-cta" if label == "Start Enrollment" else ""))

def kicker(label):
    return f'<p class="eyebrow">{e(label)}</p>'

def photo(key, sizes="(max-width: 700px) 100vw, 50vw", eager=False):
    record = PHOTO_LIBRARY[key]
    if record.get("rejected"):
        raise ValueError(f"Rejected photograph cannot be published: {key}")
    alt, ratio = record["alt"], record["width"] / record["height"]
    widths = [w for w in record["widths"] if w <= (2048 if eager else 1600)]
    width = widths[-1]
    sources = ", ".join(f"/assets/{key}-{w}.webp {w}w" for w in widths)
    priority = 'fetchpriority="high"' if eager else 'loading="lazy"'
    img = f'<img src="/assets/{key}-{width}.webp" srcset="{sources}" sizes="{sizes}" alt="{e(alt)}" width="{width}" height="{round(width/ratio)}" decoding="async" {priority}>'
    if key == "preschool-full":
        return f'<span class="preschool-photo-crop" data-photo-crop="right">{img}</span>'
    return f'<span class="photo-frame">{img}</span>'

def section(body, css=""):
    return f'<section class="section {css}"><div class="wrap">{body}</div></section>'

def heading(title, summary, category, parent=None):
    trail = link("Home", "/")
    if parent:
        trail += ' <span aria-hidden="true">/</span> ' + link(*parent)
    return f'<section class="pagehead"><div class="wrap"><nav class="crumb" aria-label="Breadcrumb">{trail} <span aria-hidden="true">/</span> <span aria-current="page">{e(title)}</span></nav>{kicker(category)}<h1>{e(title)}</h1><p class="page-intro">{e(summary)}</p></div></section>'

def page(path, title, summary, body, image_key="shared-joy"):
    PAGES[path] = (title, summary, body, image_key)

def brand():
    return '<a href="/" class="brand"><img src="/assets/crest.png" width="48" height="48" alt=""><span>Champions Academy<small>San Fernando, La Union</small></span></a>'

def header(path):
    entries = []
    for title, route, children in NAV:
        current = ' aria-current="page"' if route == path else ""
        if children:
            options = [("Overview", route)] + children
            submenu = "".join(f'<li>{link(t, r)}</li>' for t, r in options)
            entries.append(f'<li><details><summary>{e(title)}</summary><ul class="submenu">{submenu}</ul></details></li>')
        else:
            entries.append(f'<li><a href="{route}"{current}>{title}</a></li>')
    return f'''<a class="skip" href="#main">Skip to content</a>

    <header class="header"><div class="wrap header-row">{brand()}
    <button id="menu" type="button" aria-expanded="false" aria-controls="primary"><span class="menu-glyph" aria-hidden="true"><i></i><i></i><i></i></span><span class="menu-label">Explore</span></button>
    <nav id="primary" aria-label="Primary"><div class="mega-inner"><div class="mega-links"><p class="eyebrow">Discover Champions</p><ul class="nav-list">{''.join(entries)}</ul></div><div class="mega-academics"><p class="eyebrow">Find their next chapter</p><div class="mega-grid">{''.join(f'<a href="{route}" class="mega-card">{photo(p["image"],"(max-width:940px) 30vw, 20vw")}<div><small>{e(p["stage"])}</small><strong>{e(p["name"])}</strong><span aria-hidden="true">↗</span></div></a>' for route,p in PROGRAMS.items())}</div><div class="mega-quick">{link("Admissions requirements","/requirements/","text-link")}{link("Meet our teachers","/faculty/","text-link")}</div></div></div></nav>
    <div class="header-tools"><button class="search-trigger" id="search-trigger" aria-label="Search website" type="button"><svg aria-hidden="true" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/></svg></button>{button("Start Enrollment",FORM_LINK,"header-cta")}</div></div></header>
    <dialog class="search-dialog" id="site-search" aria-labelledby="search-title"><div class="search-head"><h2 id="search-title">Find your way.</h2><button type="button" data-close-search aria-label="Close search">×</button></div><label for="site-query">Search Champions Academy</label><input id="site-query" type="search" placeholder="Try admissions, teachers, or preschool…" autocomplete="off"><p class="search-status" role="status"></p><ul class="search-results"></ul></dialog>'''

def footer():
    destinations = [("Our School","/about/"),("Programs","/program/"),("Admissions","/admissions/"),("Requirements","/requirements/"),("Contact","/contact/"),("News & events","/news/"),("Facebook",FACEBOOK),("Instagram",INSTAGRAM),("Privacy","/privacy/")]
    return f'''<footer class="footer"><div class="wrap footer-main"><div class="footer-identity">{brand()}<div class="footer-contacts">{link("(072) 700 2700","tel:+63727002700")}{link("0976 111 0320","tel:+639761110320")}{link("info@champions.edu.ph","mailto:info@champions.edu.ph")}</div></div><nav class="footer-nav" aria-label="Footer">{''.join(link(label,url) for label,url in destinations)}</nav></div><div class="wrap footer-base"><span>© Champions Academy</span><span>Producing Champions in Life</span></div></footer>'''


def browse_cards(entries):
    return '<div class="browse-grid">' + ''.join(f'<a class="browse-card" href="{e(url)}"><h3>{e(title)}</h3></a>' for title,copy,url in entries) + '</div>'


def program_cards():
    cards = []
    visuals = [("preschool-full", "Preschool"), ("grade-one-full", "Grade School"), ("science-friends", "Junior High School")]
    for (route, program), (visual, _) in zip(PROGRAMS.items(), visuals):
        name, stage = program["name"], program["stage"]
        cards.append(f'<article class="program-card"><a href="{route}" class="program-link">{photo(visual,"(max-width:700px) 100vw, 33vw")}<div>{kicker(stage)}<h3>{e(name)}</h3><p>{e(program["intro"])}</p><span class="text-link">Explore program <span aria-hidden="true">↗</span></span></div></a></article>')
    return '<div class="program-grid">' + "".join(cards) + '</div>'

def values_pair():
    return f'<div class="values-pair"><details class="browse-disclosure"><summary>Our vision</summary><p>{e(VISION)}</p></details><details class="browse-disclosure"><summary>Our mission</summary><p>{e(MISSION)}</p></details></div>'


def invitation():
    return section(f'''{kicker("Admissions")}<h2>Their next chapter<br><span class="heading-continuation">starts here.</span></h2>
    <div class="actions">{button("Start Enrollment",FORM_LINK)}{button("View requirements","/requirements/","outline light")}{button("Contact Admissions","mailto:"+EMAIL,"outline contact-admissions")}</div>''',"invite")



def moment_card(key, sizes="(max-width: 600px) 100vw, (max-width: 940px) 45vw, 440px"):
    record = PHOTO_LIBRARY[key]
    return f'<figure class="moment-card" data-category="{record["category"]}"><div class="school-photo">{photo(key, sizes)}</div></figure>'


def life_browser():
    scenes = [
        ("Cooking together", "", "cooking-group-2026"),
        ("In the game", "", "cooking-together"),
        ("Exploring space", "", "science-friends"),
        ("Creating together", "", "mural-full"),
    ]

    tabs = "".join(f'<button type="button" role="tab" id="life-tab-{i}" aria-controls="life-panel-{i}" aria-selected="{str(not i).lower()}" tabindex="{0 if not i else -1}"><span>{title}</span></button>' for i,(title,copy,key) in enumerate(scenes))
    panels = "".join(f'<div role="tabpanel" id="life-panel-{i}" aria-labelledby="life-tab-{i}" tabindex="0" {"hidden" if i else ""}>{moment_card(key, "(max-width: 700px) 100vw, 60vw")}</div>' for i,(title,copy,key) in enumerate(scenes))
    return f'<div class="life-browser"><div class="life-tabs" role="tablist" aria-label="Explore school life" aria-orientation="vertical" hidden>{tabs}</div><div class="life-panels">{panels}<p class="life-status" role="status"></p></div></div>'


def front_carousel():
    keys = ["family-day", "grade-one-full", "hands-up-2026", "campus-joy"]
    slides = []
    for i,key in enumerate(keys):
        video = '<video class="hero-film" muted loop playsinline preload="none" data-film="/media/champions-v2-hero.mp4" aria-hidden="true"></video>' if i == 0 else ""
        slides.append(f'<div class="front-slide" role="group" aria-roledescription="slide" aria-label="{i+1} of {len(keys)}" aria-hidden="{str(bool(i)).lower()}">{photo(key,"100vw",not i)}{video}</div>')
    return f'''<div class="hero-scene front-carousel" data-front-carousel role="region" aria-roledescription="carousel" aria-label="Current school-year highlights">
    <div class="front-window" data-front-track tabindex="0" aria-label="School-year photographs and film">{''.join(slides)}</div>
    <div class="front-meta"><span class="hero-reel-label">CAMPUS IN MOTION</span><div class="front-controls" hidden>
    <span class="front-count" data-front-count>01 / {len(keys):02d}</span><span class="reel-timer" aria-hidden="true"><i></i></span>
    <button type="button" data-front-prev aria-label="Previous front-page photo">←</button><button type="button" data-front-next aria-label="Next front-page photo">→</button><button type="button" data-front-toggle aria-label="Pause front-page photos">Pause</button></div></div></div>'''

def stage_links():
    return '<div class="stage-links wrap">'+''.join(f'<a href="{route}"><span><small>{e(p["stage"])}</small>{e(p["name"])}</span></a>' for route,p in PROGRAMS.items())+'</div>'

def parallax_home():
    bg = photo("grade-one-full", "100vw", True)
    return f'''<section class="parallax-hero scroll-scene" aria-label="Welcome to Champions Academy">
        <div class="parallax-stage">
            <div class="scene-plane hero-background">{bg}</div>
            <div class="hero-wash" aria-hidden="true"></div>
            <div class="parallax-title">{kicker("San Fernando, La Union")}<h1><span>Producing Champions</span><em>in Life.</em></h1><a class="parallax-primary" href="/admissions/">Discover admissions <span aria-hidden="true">↗</span></a></div>
            <div class="scene-plane hero-foreground fg-child" aria-hidden="true">{bg}</div>
            <div class="scene-plane hero-foreground fg-table" aria-hidden="true">{bg}</div>
            <div class="parallax-intro" data-visible="false"><p>Champions Academy is a Christian school in San Fernando, La Union, where children grow in faith and confidence from Preschool to Junior High.</p><a href="/about/" class="scene-link">Get to know Champions <span aria-hidden="true">↗</span></a></div>
            <a href="#welcome" class="parallax-scroll" aria-label="Skip to our school community"><span>Scroll to discover</span><i aria-hidden="true">↓</i></a>
            <div class="scene-meter" aria-hidden="true"><span></span></div>
        </div>
    </section>'''

def photo_belt():
    keys = ["friends-after-class","classroom-joy","volcano-full","puppet-projects-2026","science-friends","culture-2026","hands-up-2026","school-project-november-2026","mural-full","schoolyard-2026"]
    slides=''.join(f'<figure class="belt-photo">{photo(k,"(max-width:700px) 50vw, 30vw")}</figure>' for k in keys)
    return f'''<section id="welcome" class="belt-scene scroll-scene" aria-label="Our school community">
        <div class="belt-stage">
          <div class="belt-track">{slides}</div>
          <div class="belt-card">{kicker("The heart of Champions")}<h2>A place to grow.<br>A community for life.</h2><p>Growing in faith, learning and friendship since 2016. From Nursery through Grade 10, with teachers and families working together.</p><a class="scene-link" href="/values/">Our vision and mission <span aria-hidden="true">↗</span></a><span class="belt-quote" aria-hidden="true">✦</span></div>
        </div>
    </section>'''

def campus_explorer():
    spots = [
        ("learning","Learning and discovery","Hands-on learning","From play in Preschool to practical problem-solving in Junior High, learning is built around developing skills for life.","grade-one-full","/program/","Explore academics"),
        ("faith","Faith and character","Faith at the foundation","Christian values guide everyday learning, friendships and choices. Our mission is to honor God, build a solid foundation and equip children with life skills.","bible-full","/values/","Our vision & values"),
        ("community","Our community","Families and teachers, together","The Champions Center is home to Champions Academy and Champions Community. The school began in 2016, growing out of the church community and Make Kids Smile Foundation.","family-day","/history/","Read our story"),
    ]
    pins = ''.join(f'<button class="campus-pin pin-{slug}" data-campus="{slug}" type="button"><span class="pin-marker" aria-hidden="true">+</span><span>{e(label)}</span></button>' for slug,label,title,copy,visual,route,cta in spots)
    dialogs = ''.join(f'''<dialog class="campus-dialog" id="campus-{slug}" aria-labelledby="campus-title-{slug}"><button class="campus-close" data-close-campus type="button" aria-label="Close {e(label)}">×</button><div class="campus-copy">{kicker(label)}<h2 id="campus-title-{slug}">{e(title)}</h2><p>{e(copy)}</p><a href="{route}" class="scene-link">{e(cta)} <span aria-hidden="true">↗</span></a></div><figure>{photo(visual,"(max-width:700px) 100vw, 50vw")}<figcaption>Champions Academy · San Fernando, La Union</figcaption></figure></dialog>''' for slug,label,title,copy,visual,route,cta in spots)
    return f'''<section class="campus-scene scroll-scene"><div class="campus-stage">
        <div class="campus-panorama">{photo("family-day","100vw",False)}</div><div class="campus-shade"></div>
        <div class="campus-heading"><p class="eyebrow">Life at the Champions Center</p><h2>Every day,<br>something to discover.</h2><p>Choose a highlight to explore the school experience.</p></div>
        <div class="campus-pins" aria-label="Explore school highlights">{pins}</div>
        <a class="campus-directions" href="{e(MAP)}"><span>F. Ortega Highway, San Fernando</span><span aria-hidden="true">↗</span></a>
        {dialogs}</div></section>'''

def canvas_story():
    items = [
        ("photo-tile tile-discovery","Hands-on learning","The joy of discovery","volcano-full","/school-life/"),
        ("photo-tile tile-friends","Together","Friendship and belonging","friends-after-class","/school-life/"),
        ("photo-tile tile-create","The classroom","Learning through creativity","mural-full","/school-life/"),
        ("photo-tile tile-faith","Christian character","Faith for everyday life","bible-full","/values/"),
        ("photo-tile tile-projects","School life","Ideas become real projects","school-project-november-2026","/school-life/"),
        ("photo-tile tile-culture","Celebrations","Exploring the world together","culture-2026","/school-life/"),
    ]
    images=''.join(f'<a class="canvas-tile {cls}" href="{href}">{photo(visual,"(max-width:700px) 100vw, 50vw")}<div><small>{e(cat)}</small><strong>{e(title)}</strong><span aria-hidden="true">↗</span></div></a>' for cls,cat,title,visual,href in items)
    return f'''<section class="diagonal-scene scroll-scene" aria-labelledby="canvas-title">
        <div class="diagonal-stage"><div class="school-canvas">
            <div class="canvas-intro">{kicker("A school in motion")}<h2 id="canvas-title">Champions<br>at a glance.</h2><p>Real moments from the school community, faith, discovery, and friendship.</p></div>
            <div class="canvas-tile fact-tile fact-year"><strong>2016</strong><span>Champions Academy established</span></div>
            {images}
            <div class="canvas-tile fact-tile fact-levels"><strong>3</strong><span>School levels<br>Nursery–Grade 10</span></div>
            <button type="button" class="canvas-tile canvas-film" data-open-film>{photo("family-day","(max-width:700px) 100vw, 50vw")}<div><small>School film</small><strong>See Champions in motion</strong><span aria-hidden="true">▶</span></div></button>
            <div class="canvas-tile fact-tile fact-history"><strong>1992</strong><span>The story of our church community begins</span></div>
            <div class="canvas-outro"><h3>Whole-life development, grounded in Christ.</h3><a href="/school-life/" class="scene-link">Explore school life <span aria-hidden="true">↗</span></a></div>
        </div><div class="diagonal-indicator"><span>EXPLORE CHAMPIONS</span><i aria-hidden="true"></i></div></div>
        <dialog id="campus-film" class="campus-dialog film-dialog" aria-label="Champions Academy school film"><button class="campus-close" type="button" data-close-film aria-label="Close the school film">×</button><video controls playsinline preload="none" data-src="/media/champions-v2-hero.mp4" aria-label="Silent school film"></video><p>Champions Academy · School community</p></dialog>
    </section>'''

def school_panels():
    visual = ["preschool-laughter", "science-in-action", "schoolbooks-full"]
    cards=[]
    for (route,p),img in zip(PROGRAMS.items(),visual):
        cards.append(f'''<a class="school-panel" href="{route}">{photo(img,"(max-width:700px) 100vw, 34vw")}<div class="panel-title">{kicker(p["stage"])}<h3>{e(p["name"])}</h3></div><div class="panel-details"><p>{e(p["intro"])}</p><span>Explore program <b aria-hidden="true">↗</b></span></div></a>''')
    return f'''<section class="school-panel-section" aria-labelledby="school-panels-title"><div class="panel-section-head">{kicker("Academic programs")}<h2 id="school-panels-title">Every stage matters.</h2></div><div class="school-panels">{''.join(cards)}</div></section>'''

def footer_reveals():
    options=[("Admissions","school-project-november-2026","/admissions/"),("Our school","school-gathering","/about/"),("Contact","friends-full","/contact/")]
    return '<section class="closing-reveals" aria-label="Continue exploring">'+''.join(f'<a class="closing-reveal" href="{href}">{photo(img,"(max-width:700px) 100vw, 33vw")}<strong>{e(title)}</strong><b aria-hidden="true">↗</b></a>' for title,img,href in options)+'</section>'

home = parallax_home() + photo_belt() + campus_explorer() + canvas_story() + school_panels() + footer_reveals()
page("/", "Producing Champions in Life", "A Christ-centered learning community in San Fernando, La Union, with Preschool, Grade School and Junior High School.", home, "campus-joy")


def standard(route, title, intro, category, body, parent=None, image_key="shared-joy"):
    visual = PROGRAMS.get(route, {}).get("image")
    top = heading(title,intro,category,parent)
    if visual:
        content = top.split('<div class="wrap">', 1)[1].rsplit('</div></section>', 1)[0]
        top = f'<section class="pagehead uncropped-heading"><div class="wrap pagehead-layout"><div>{content}</div><figure>{photo(visual,"(max-width:940px) 100vw, 50vw",True)}</figure></div></section>'
    elif route in ("/history/", "/about/", "/school-life/", "/contact/", "/admissions/"):
        content = top.split('<div class="wrap">', 1)[1].rsplit('</div></section>', 1)[0]
        scene = photo({"/history/":"friends-after-class", "/about/":"joyful-classroom", "/school-life/":"school-gathering", "/contact/":"family-day", "/admissions/":"school-project-november-2026"}[route], "(max-width:940px) 100vw, 50vw", True)
        top = f'<section class="pagehead uncropped-heading"><div class="wrap pagehead-layout"><div>{content}</div><figure class="story-school-photo">{scene}</figure></div></section>'
    page(route,title,intro,top+body,image_key)

standard("/about/","About Champions Academy","Faith, active learning and a close school community.","About",
    section(f'''<div class="split"><div><h2>Learn. Grow. Belong.</h2><p>Hands-on learning, Christian character and a strong partnership with families.</p></div>{photo("grade-one-discovery")}</div>''')+
    section('''<div class="reading" id="history"><h2>History</h2><h3>Our Journey at Champions Academy</h3>
<p><strong>Foundation and Growth:</strong> Champions Academy originated from the San Fernando Christian Community (SFCC), established in 1992 by Missionary Timothy Lee Warden and a small team of local Christians. Initially meeting in homes and rented spaces, the community grew and eventually moved to its permanent location along F. Ortega Highway. This multipurpose campus “The Champions Center” is now the home of both the PreK-10th grade school, “Champions Academy” and the vibrant church family “Champions Community”. Our ever-expanding facilities and community reflects our commitment to whole-life development from childhood through adulthood, with a focus on multigenerational nurturing to cultivate champions in life.</p>
<p><strong>Make Kids Smile Foundation:</strong> Founded in 2004 by Timothy Warden and his wife Bambi, this outreach program of SFCC addresses the needs of vulnerable children through health, education, and feeding programs. The growing demand led to the establishment of Champions Academy in 2016, aiming to provide quality education based on Christian principles.</p>
<p><strong>Expansion and Future Goals:</strong> Starting with just four students, Champions Academy has experienced remarkable growth, now with early education, elementary, and high school levels. With sustained support and trust from the City of San Fernando, we continue to expand and enhance our educational programs, with the guidance and favor of God in every step.</p></div>''')+
    section('<h2>Explore Champions</h2>'+browse_cards([("Our story","From outreach to a growing school.","/history/"),("What guides us","Our vision, mission and values.","/values/"),("Meet the team","Leadership, teachers and campus care.","/faculty/")]),"tint"))

standard("/history/","Our story","Our beginnings. Our community. Our growth.","About",
    section('''<ol class="timeline"><li><strong>1992</strong><div><h2>San Fernando Christian Community</h2><p>Timothy Lee Warden and local Christians establish the community behind the school.</p></div></li>
    <li><strong>2004</strong><div><h2>Make Kids Smile Foundation</h2><p>Timothy and Bambi Warden begin health, education and feeding outreach for children.</p></div></li>
    <li><strong>2016</strong><div><h2>Champions Academy opens</h2><p>Champions opens, growing from early education through Junior High.</p></div></li></ol>'''),("About","/about/"))

standard("/values/","Vision, mission & values","Explore the values behind school life.","About",
    section(values_pair())+section('''<div class="reading"><h2>What guides us</h2><div class="values-grid"><article><h3>Grace</h3><p>Care and compassion in every relationship.</p></article><article><h3>Commitment to Growth</h3><p>Keep asking, practicing and growing.</p></article><article><h3>Leadership Reproduction</h3><p>Leaders who help others grow.</p></article><article><h3>Excellence</h3><p>Care and commitment in our work.</p></article><article><h3>Family</h3><p>Parents, teachers and children, together.</p></article></div><h2>Character in everyday life</h2>
    <ul class="character-list"><li>Christ-likeness</li><li>Honoring</li><li>Integrity</li><li>Leadership</li><li>Discipline</li></ul></div>''',"tint"),("About","/about/"))

def faculty_directory():
    teams = [
        ("leadership", "President & Principal"),
        ("administration", "Administration"),
        ("teachers", "Teachers"),
        ("security", "Security"),
    ]
    links = "".join(link(title, "#" + slug) for slug, title in teams)
    blocks = [f'<nav class="staff-links" aria-label="Staff sections">{links}</nav>']
    for slug, title in teams:
        people = [p for p in FACULTY if p["group"] == slug]
        profiles = []
        for person in people:
            portrait = '<div class="staff-photo blank" aria-hidden="true"></div>'
            if person.get("portrait"):
                portrait = f'<div class="staff-photo"><img src="/assets/{e(person["portrait"])}" width="615" height="990" alt="" loading="lazy"></div>'
            profiles.append(f'<article>{portrait}<h3>{e(person["name"])}</h3><p>{e(person["role"])}</p></article>')
        blocks.append(f'<section id="{slug}" class="staff-team" aria-labelledby="{slug}-title"><h2 id="{slug}-title">{e(title)}</h2><div class="staff-list">{"".join(profiles)}</div></section>')
    return "".join(blocks)



standard("/faculty/","Leadership & faculty","Meet our leadership, teachers and campus team.","About",
    section(faculty_directory(), "staff-directory"),("About","/about/"))
standard("/program/","Academic programs","Choose their school level.","Academics",
    section(program_cards())+invitation())
for route,p in PROGRAMS.items():
    items = "".join(f'<article><h3>{e(title)}</h3><p>{e(copy)}</p></article>' for title,copy in p["areas"])
    body = section(f'<div class="reading"><h2>At a glance</h2><div class="area-list">{items}</div></div>')
    body += section(f'<div class="notice"><h2>Entry guidance</h2><p>{e(p["guidance"])}</p><div class="actions">{button("Start Enrollment",FORM_LINK)}{button("Ask Admissions","mailto:"+EMAIL,"outline")}</div></div>',"tint")
    standard(route,p["name"],p["intro"],p["stage"],body,("Academics","/program/"),p["image"])

steps = [
    ("Explore the programs","Choose their school level.","/program/"),
    ("Review requirements","Prepare the documents that apply.","/requirements/"),
]
standard("/admissions/","A new chapter starts here.","Choose a school level. Prepare your documents. Start their application.","Admissions",
    section('<div class="admissions-choice"><div>'+kicker("Find your place")+'<h2>Where will their<br><span class="heading-continuation">journey begin?</span></h2></div><div><label for="school-level">Your child’s school level</label><select id="school-level"><option value="">Select a school level</option>'+''.join(f'<option value="{route.strip("/")}">{p["name"]} · {p["stage"]}</option>' for route,p in PROGRAMS.items())+'</select><div id="level-guidance" aria-live="polite">'+''.join(f'<p data-level="{route.strip("/")}" hidden>{e(p["guidance"])} {link("Explore "+p["name"],route)}</p>' for route,p in PROGRAMS.items())+'</div></div></div>')+
    section('<div class="section-intro"><div>'+kicker("Your next steps")+'<h2>We’ll take it<br><span class="heading-continuation">one step at a time.</span></h2></div></div><ol class="steps">'+''.join(f'<li><h3>{link(title,route)}</h3></li>' for title,copy,route in steps)+'</ol><div class="actions">'+button("Start Enrollment",FORM_LINK,"registration-link")+link("Ask Admissions","mailto:"+EMAIL,"text-link")+'</div>',"tint"))
title, summary, body, key = PAGES["/admissions/"]
page("/admissions/",title,summary,body+section('''<div class="faq"><h2>FAQs</h2><details><summary>Which school levels do you offer?</summary><p>Preschool, Grade School (Grades 1–6) and Junior High (Grades 7–10). Ask Admissions about placement.</p></details><details><summary>Can returning students use the same application?</summary><p>Yes. Choose Returning Student in the enrollment application.</p></details><details><summary>Where can I ask about fees and availability?</summary><p>Contact Admissions at <a href="mailto:enroll@champions.edu.ph">enroll@champions.edu.ph</a> or call <a href="tel:+63727002700">(072) 700 2700</a> for current tuition, schedules and grade availability.</p></details><details><summary>What happens after I complete the application?</summary><p>Ask Admissions about documents, placement and next steps.</p></details></div>'''),key)
standard("/requirements/","Admission requirements","Prepare these documents, then confirm what applies with Admissions.","Admissions",
    section('<div class="reading"><h2>Document checklist</h2><p>Confirm the current checklist for your child’s level.</p><ul class="checklist">'+
        ''.join(f'<li><strong>{e(label)}</strong><p>{e(copy)}</p></li>' for label,copy in REQUIREMENTS)+'</ul>'+
        f'<div class="actions">{button("Start Enrollment",FORM_LINK)}{link("Ask Admissions","mailto:"+EMAIL,"text-link")}</div></div>'),("Admissions","/admissions/"))
standard("/pre-register/","Your Champions journey.","Choose New Student or Returning Student in the school’s application.","Student enrollment",
    section(f'''<div class="enrollment-toolbar"><div><h2>Online enrollment</h2><p>Have learner details and documents ready.</p></div><a class="button outline" href="{e(FORM.replace('&embed=1',''))}" target="_blank" rel="noopener">Open form in a new tab</a></div><iframe id="caEnrollFrame" src="{e(FORM)}" title="Champions Academy student enrollment application" loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe><div class="enrollment-help"><div><h3>Need a hand?</h3><p>Open the form in a new tab or ask Admissions.</p></div><div>{link("Review requirements","/requirements/","text-link")}{link("Ask Admissions","mailto:"+EMAIL,"text-link")}</div></div>'''),("Admissions","/admissions/"))

school_gallery = '<div class="gallery-filters" hidden role="group" aria-label="Filter school photographs">' + ''.join(f'<button type="button" data-filter="{label}" aria-pressed="{str(label == "All moments").lower()}">{label}</button>' for label in ["All moments", "Learning", "Together", "Celebrations"]) + '</div><p class="gallery-count" aria-live="polite"></p>'
current_album = ["philippines-2026", "movement-2026", "classroom-pose-2026", "event-smile-2026", "classroom-curiosity", "classroom-happiness-2026", "hands-on-discovery-2026", "gathering-joy-2026", "practical-skills-2026"]
archive_album = ["volcano-full", "print-full", "cards-full", "space-costumes", "friends-full", "project-full", "ready-full"]
school_gallery = '<div class="gallery-filters" hidden role="group" aria-label="Filter school photographs">' + ''.join(f'<button type="button" data-filter="{label}" aria-pressed="{str(label == "All moments").lower()}">{label}</button>' for label in ["All moments", "Learning", "Together", "Celebrations"]) + '</div><p class="gallery-count" aria-live="polite"></p>'
school_gallery += '<h3>SY 2026–2027</h3><div class="moments-grid all-moments">' + ''.join(moment_card(key) for key in current_album) + '</div>'
school_gallery += '<div class="archive-intro"><h3>From the school archive</h3></div><div class="moments-grid all-moments">' + ''.join(moment_card(key) for key in archive_album) + '</div>'

standard("/school-life/","This is life at Champions.","School days, shared smiles and new discoveries.","Campus & community",
    section(school_gallery, "life-section")+
    section(f'<div class="social-story"><div>{kicker("Keep in touch")}<h2>More from Champions.</h2><p>School updates, photos and videos.</p>{button("Visit our Facebook page", FACEBOOK)}</div></div>',"tint")+invitation(),image_key="joyful-classroom")
def announcements():
    if not ANNOUNCEMENTS:
        return f'<div class="notice"><h2>School updates</h2><p>See current school announcements on Facebook.</p>{button("Visit Champions Academy on Facebook",FACEBOOK)}</div>'
    return "".join(f'<article class="notice"><time datetime="{e(a["date"])}">{e(a["date"])}</time><h2>{e(a["title"])}</h2><p>{e(a["summary"])}</p></article>'
                   for a in sorted(ANNOUNCEMENTS,key=lambda a:a["date"],reverse=True))
standard("/news/","News & events","School announcements and events.","School life",section(kicker("Latest updates")+announcements(),"news-current"),("School life","/school-life/"))

archive_entries = []
for date, slug, title, summary in ARCHIVE:
    route = "/blog/" + date.replace("-", "/") + "/" + slug + "/"
    standard(route,title,summary,"From the 2017 archive",section(link("Back to the news archive","/news/#archive","text-link")),("News & events","/news/"))
    archive_entries.append(f'<li><time datetime="{date}">{date}</time>{link(title+"",route)}</li>')
title, summary, body, key = PAGES["/news/"]
page("/news/",title,summary,body+section('<h2 id="archive">From the 2017 archive</h2><ul class="archive-list">'+''.join(archive_entries)+'</ul>',"tint"),key)

directory = [
    ("General inquiries","info@champions.edu.ph"),("Enrollment",EMAIL),
    ("Technical support","tech@champions.edu.ph"),("Financial transactions","finance@champions.edu.ph"),
]
standard("/contact/","Contact Champions Academy","Find the campus or reach the school office.","Contact",
    section(f'''<div class="split"><div><h2>School office</h2><address>{e(ADDRESS)}</address>
    <p>Monday–Friday, 8:00 AM–4:00 PM</p>
    <p>{link("(072) 700 2700","tel:+63727002700","text-link")}<br>{link("0976 111 0320","tel:+639761110320","text-link")}</p>
    <div class="actions">{button("Get directions",MAP)}{link("Ask Admissions","mailto:"+EMAIL,"text-link")}</div></div></div>''')+
    section('<h2>Email directory</h2><dl class="directory">'+''.join(f'<div><dt>{label}</dt><dd>{link(email,"mailto:"+email)}</dd></div>' for label,email in directory)+'</dl>',"tint"),image_key="learning-together")

standard("/privacy/","Website & registration privacy","How the website and enrollment application handle information.","For families",
    section(f'''<div class="privacy-topics"><details class="browse-disclosure"><summary>Public website</summary><p>The public pages use no analytics scripts. The registration page loads the school’s separate enrollment application. Contact links open your phone or email application.</p>
    </details><details class="browse-disclosure"><summary>Online enrollment application</summary><p>The registration page embeds the school’s existing enrollment application, hosted on Google Apps Script. Learner information is submitted to that application. This public website does not create a separate student database. Review the school’s notice before entering information and contact Admissions about access, use and retention.</p>
    </details><details class="browse-disclosure"><summary>Questions about learner information</summary><p>Parents and guardians can contact the school at {link("info@champions.edu.ph","mailto:info@champions.edu.ph")} for its current privacy notice and guidance on access or correction requests.</p></details></div>'''))
standard("/summer-class/","Summer classes","Explore summer availability with Admissions.","Programs",
    section(f'<div class="notice"><h2>Check availability</h2><p>Ask Admissions about availability, ages and registration dates.</p>{button("Ask Admissions","mailto:"+EMAIL)}</div>'))

REDIRECTS = {
    "/home/gradeschool/": "/grade-school/",
    "/home/": "/",
    "/blog/": "/news/",
    "/blog/2017/10/18/quick-preview-of-the-nursery-class/": "/preschool/",
}
# Search metadata is independent of the visual headlines so the design stays intact.
SEO = {
    "/": ("Champions Academy | Christian School in San Fernando, La Union",
          "Discover Champions Academy, a Christ-centered private school in San Fernando, La Union. Explore Nursery to Grade 10, admissions and campus life."),
    "/about/": ("About Champions Academy | Christian School in La Union",
                "Get to know Champions Academy in San Fernando, La Union: our Christian learning community, history, school culture and partnership with families."),
    "/history/": ("School History | Champions Academy, La Union",
                  "Learn how Champions Academy grew from San Fernando Christian Community and Make Kids Smile Foundation into a Christian school founded in 2016."),
    "/values/": ("Vision, Mission & Values | Champions Academy",
                 "Explore the vision, mission and Christian values that guide learning, character formation and service at Champions Academy in San Fernando, La Union."),
    "/faculty/": ("Leadership & Faculty | Champions Academy, La Union",
                  "Meet the leadership, teachers and campus support team of Champions Academy, a Christian school in San Fernando, La Union."),
    "/program/": ("Academic Programs | Champions Academy, San Fernando",
                   "Explore Nursery, Kindergarten, Grade School and Junior High School at Champions Academy in San Fernando, La Union, from early learning to Grade 10."),
    "/preschool/": ("Preschool & Kindergarten | Champions Academy, La Union",
                     "Explore Nursery and Kindergarten at Champions Academy, San Fernando, La Union. Discover early learning through play, language, numbers and friendship."),
    "/grade-school/": ("Grade School (Grades 1–6) | Champions Academy, La Union",
                        "Explore Grades 1–6 at Champions Academy in San Fernando, La Union, with academic foundations, Christian character and family partnership."),
    "/junior-high-school/": ("Junior High School (Grades 7–10) | Champions Academy",
                              "Explore Grades 7–10 at Champions Academy, San Fernando, La Union, with academic development, Christian character, leadership and digital skills."),
    "/admissions/": ("Admissions & Enrollment | Champions Academy, La Union",
                      "Learn how to enroll at Champions Academy in San Fernando, La Union. Explore school levels, prepare requirements and contact Admissions for current details."),
    "/requirements/": ("Enrollment Requirements | Champions Academy, La Union",
                       "Find the documents to prepare for enrollment at Champions Academy. Confirm grade-specific requirements with Admissions in San Fernando, La Union."),
    "/pre-register/": ("Online Enrollment | Champions Academy, San Fernando",
                        "Find the Champions Academy online enrollment application for new and returning students. Contact Admissions for current availability and next steps."),
    "/school-life/": ("School Life & Campus | Champions Academy, La Union",
                       "Discover campus life at Champions Academy in San Fernando, La Union, with hands-on learning, school activities, friendships and Christian community."),
    "/news/": ("School News & Events | Champions Academy, La Union",
               "Explore school news, events and archived stories from Champions Academy in San Fernando, La Union."),
    "/contact/": ("Contact & Location | Champions Academy, San Fernando",
                  "Find Champions Academy on F. Ortega Highway, Santiago Norte, San Fernando City, La Union. Contact the school office for enrollment inquiries."),
    "/privacy/": ("Website & Enrollment Privacy | Champions Academy",
                  "Learn how the Champions Academy website and the school's online enrollment application handle information, and where to send privacy questions."),
    "/summer-class/": ("Summer Classes | Champions Academy, La Union",
                       "Ask Champions Academy Admissions about summer class availability, age groups and registration dates in San Fernando, La Union."),
}

BREADCRUMB_PARENT = {
    "/history/": "/about/", "/values/": "/about/", "/faculty/": "/about/",
    "/preschool/": "/program/", "/grade-school/": "/program/",
    "/junior-high-school/": "/program/", "/summer-class/": "/program/",
    "/requirements/": "/admissions/", "/pre-register/": "/admissions/",
    "/news/": "/school-life/",
}
BREADCRUMB_LABEL = {
    "/about/": "About", "/program/": "Academics", "/admissions/": "Admissions",
    "/school-life/": "School Life", "/news/": "News & Events",
    "/requirements/": "Enrollment Requirements", "/pre-register/": "Online Enrollment",
}

def structured_data(path, title, summary):
    canonical = ORIGIN + path
    school_id, website_id = ORIGIN + "/#school", ORIGIN + "/#website"
    school = {
        "@type": "School", "@id": school_id, "name": NAME, "url": ORIGIN + "/",
        "description": SEO["/"][1],
        "address": {"@type": "PostalAddress", "streetAddress": "F. Ortega Highway, Santiago Norte",
                    "addressLocality": "City of San Fernando", "addressRegion": "La Union", "addressCountry": "PH"},
        "logo": {"@type": "ImageObject", "url": ORIGIN + "/assets/crest.png"},
        "telephone": "+63 72 700 2700", "email": EMAIL, "sameAs": [FACEBOOK, INSTAGRAM],
        "hasMap": MAP,
    }
    website = {"@type": "WebSite", "@id": website_id, "url": ORIGIN + "/", "name": NAME,
               "publisher": {"@id": school_id}, "inLanguage": "en-PH"}
    webpage = {"@type": "AboutPage" if path == "/about/" else "ContactPage" if path == "/contact/" else "WebPage",
               "@id": canonical + "#webpage", "url": canonical, "name": title, "description": summary,
               "isPartOf": {"@id": website_id}, "about": {"@id": school_id}, "inLanguage": "en-PH"}
    graph = [school, website, webpage]
    if path != "/":
        trail = [path]
        parent = "/news/" if path.startswith("/blog/") else BREADCRUMB_PARENT.get(path)
        while parent:
            trail.insert(0, parent)
            parent = BREADCRUMB_PARENT.get(parent)
        trail.insert(0, "/")
        breadcrumb_id = canonical + "#breadcrumb"
        breadcrumb = {"@type": "BreadcrumbList", "@id": breadcrumb_id, "itemListElement": [
            {"@type": "ListItem", "position": i, "name": "Home" if route == "/" else BREADCRUMB_LABEL.get(route, PAGES[route][0]),
             "item": ORIGIN + route} for i, route in enumerate(trail, 1)]}
        webpage["breadcrumb"] = {"@id": breadcrumb_id}
        graph.append(breadcrumb)
    return {"@context": "https://schema.org", "@graph": graph}

def document(path, title, summary, body, key, missing=False):
    canonical = ORIGIN+path
    full_title, summary = SEO.get(path, (f"{title} | Champions Academy", summary))
    meta = '<meta name="robots" content="noindex">' if missing else f'<meta name="robots" content="noindex,follow"><link rel="canonical" href="{e(canonical)}">'
    schema_markup = "" if missing else '<script type="application/ld+json">' + json.dumps(structured_data(path, full_title, summary), ensure_ascii=True).replace("</", "<\\/") + '</script>'
    return f'''<!doctype html><html lang="en-PH"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(full_title)}</title>
<meta name="description" content="{e(summary)}">{meta}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:locale" content="en_PH">
<meta property="og:title" content="{e(full_title)}"><meta property="og:description" content="{e(summary)}">
<meta property="og:url" content="{e(canonical)}"><meta property="og:image" content="{e(ORIGIN)}/social/champions-academy-v3.jpg">
<meta property="og:image:secure_url" content="{e(ORIGIN)}/social/champions-academy-v3.jpg"><meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Champions Academy, San Fernando, La Union, with a smiling student wearing a backpack">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(full_title)}"><meta name="twitter:description" content="{e(summary)}"><meta name="twitter:image" content="{e(ORIGIN)}/social/champions-academy-v3.jpg">
<link rel="preload" href="/fonts/dm-sans-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/assets/crest.png"><link rel="stylesheet" href="/styles.css?v=champions-v2-3-1">
{schema_markup}<script src="/navigation.js?v=champions-v2-3-1" defer></script>
</head><body class="route-{e(path.strip("/").replace("/","-") or "home")}"><div class="page-curtain" aria-hidden="true"><span></span><span></span><span></span></div>{header(path)}<main id="main" tabindex="-1">{body}</main>{footer()}</body></html>'''

def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    shutil.copytree(ROOT/"static",DIST)
    for path,(title,summary,body,key) in PAGES.items():
        target = DIST/path.strip("/")/"index.html"
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(document(path,title,summary,body,key),encoding="utf-8")
    (DIST/"404.html").write_text(document("/404.html","Page not found","Find your way back to Champions Academy.",heading("Page not found","This address may have moved.","Champions Academy")+section(button("Return home","/")),"shared-joy",True),encoding="utf-8")
    (DIST/"_redirects").write_text("".join(f"{alias} {target} 301\n{alias.rstrip('/')} {target} 301\n" for alias,target in REDIRECTS.items()))
    urls = "".join(f"<url><loc>{e(ORIGIN+path)}</loc></url>" for path in PAGES)
    (DIST/"sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    (DIST/"search-index.json").write_text(json.dumps([{"title": title, "summary": summary, "url": path} for path, (title, summary, _, _) in PAGES.items()], ensure_ascii=False),encoding="utf-8")
    (DIST/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n")
    print(f"Built {len(PAGES)} routes and a 404 page in {DIST}")

if __name__ == "__main__":
    build()
