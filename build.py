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
ORIGIN = os.environ.get("SITE_ORIGIN", "https://champions-bte.pages.dev").rstrip("/")
NAV = [
    
    ("Our School", "/about/", [("Our story", "/history/"), ("Vision, mission & values", "/values/"), ("Leadership & faculty", "/faculty/")]),
    ("Academics", "/program/", [(p["name"], route) for route, p in PROGRAMS.items()]),
    
    ("School Life", "/school-life/", [("News & events", "/news/")]),
    ("Contact", "/contact/", []),
]
PAGES = {}
PHOTO_LIBRARY = json.loads((ROOT / "photo-library.json").read_text(encoding="utf-8"))

def link(label, href, css=""):
    return f'<a class="{e(css)}" href="{e(href)}">{e(label)}</a>'

def button(label, href, css=""):
    return link(label, href, f"button {css}")

def kicker(label):
    return f'<p class="eyebrow">{e(label)}</p>'

def photo(key, sizes="(max-width: 700px) 100vw, 50vw", eager=False):
    record = PHOTO_LIBRARY[key]
    alt, ratio = record["alt"], record["width"] / record["height"]
    widths = record["widths"]
    width = widths[-1]
    sources = ", ".join(f"/assets/{key}-{w}.webp {w}w" for w in widths)
    priority = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img src="/assets/{key}-{width}.webp" srcset="{sources}" sizes="{sizes}" alt="{e(alt)}" width="{width}" height="{round(width/ratio)}" decoding="async" {priority}>'

def section(body, css=""):
    return f'<section class="section {css}"><div class="wrap">{body}</div></section>'

def heading(title, summary, category, parent=None):
    trail = link("Home", "/")
    if parent:
        trail += ' <span aria-hidden="true">/</span> ' + link(*parent)
    return f'<section class="pagehead"><div class="wrap"><nav class="crumb" aria-label="Breadcrumb">{trail} <span aria-hidden="true">/</span> <span aria-current="page">{e(title)}</span></nav>{kicker(category)}<h1>{e(title)}</h1><p>{e(summary)}</p></div></section>'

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
    <button id="menu" type="button" aria-expanded="false" aria-controls="primary">Menu <span aria-hidden="true">☰</span></button>
    <nav id="primary" aria-label="Primary"><ul class="nav-list">{''.join(entries)}</ul></nav>
    {button("Start Enrollment","/admissions/","header-cta")}</div></header>'''

def footer():
    return f'''<footer class="footer"><div class="wrap footer-grid">
    <div>{brand()}<p>{e(ADDRESS)}</p><p>{link("(072) 700 2700","tel:+63727002700")} · {link("0976 111 0320","tel:+639761110320")}</p>
    {link("info@champions.edu.ph","mailto:info@champions.edu.ph")}</div>
    <div><h2>Academics</h2>{''.join(link(p["name"],r) for r,p in PROGRAMS.items())}</div>
    <div><h2>For families</h2>{link("Admissions","/admissions/")}{link("Requirements","/requirements/")}{link("News & events","/news/")}{link("Contact","/contact/")}</div>
    <div><h2>Connect</h2>{link("Facebook",FACEBOOK)}{link("Instagram",INSTAGRAM)}{link("Privacy","/privacy/")}</div>
    </div><div class="wrap footer-base"><span>© Champions Academy</span><span>Producing Champions in Life</span></div></footer>'''

def program_cards():
    cards = []
    for route, program in PROGRAMS.items():
        name, stage = program["name"], program["stage"]
        cards.append(f'<article class="program-card">{photo(program["image"], "(max-width: 700px) 100vw, 33vw")}<div>{kicker(stage)}<h3>{e(name)}</h3><p>{e(program["intro"])}</p>{link(f"Explore {name}",route,"text-link")}</div></article>')
    return '<div class="program-grid">' + "".join(cards) + '</div>'

def values_pair():
    return f'<div class="values-pair"><article>{kicker("01 / Our Vision")}<p>{e(VISION)}</p></article><article>{kicker("02 / Our Mission")}<p>{e(MISSION)}</p></article></div>'

def invitation():
    return section(f'''{kicker("Admissions")}<h2>Their next chapter<br><span class="heading-continuation">starts here.</span></h2>
    <p>Choose a school level, check the documents you’ll need and open the enrollment form.</p>
    <div class="actions">{button("Start Enrollment","/admissions/")}{button("View requirements","/requirements/","outline light")}{link("Contact Admissions","mailto:"+EMAIL,"text-link")}</div>''',"invite")

def gallery():
    choices = ["finding-voice", "bright-smile", "digital-discovery", "shared-joy", "little-discoveries", "teachers-together"]
    return '<div class="moments-grid">' + ''.join(moment_card(key) for key in choices) + '</div>'


def moment_card(key, sizes="(max-width: 600px) 100vw, (max-width: 940px) 45vw, 440px"):
    record = PHOTO_LIBRARY[key]
    href = f'/assets/{key}-{record["widths"][-1]}.webp'
    return f'''<figure class="moment-card" data-category="{record['category']}">
    <a class="photo-open" href="{href}" data-caption="{e(record['caption'])}" data-source="{e(record['source'])}" aria-label="View photo: {e(record['caption'])}">
    {photo(key, sizes)}<span class="photo-enlarge" aria-hidden="true">View photo</span></a>
    <figcaption><span>{e(record['category'])}</span>{e(record['caption'])}</figcaption></figure>'''


def photo_viewer():
    return '''<dialog class="photo-dialog" aria-labelledby="viewer-caption"><div class="viewer-toolbar"><span>Life at Champions</span><button type="button" data-viewer-close>Close</button></div>
    <div class="viewer-image"><img alt="" id="viewer-image"></div><div class="viewer-bottom"><div><p id="viewer-caption"></p><a id="viewer-source" href="https://www.facebook.com/sfchampionsacademy">View photo source</a></div>
    <div class="viewer-navigation"><button type="button" data-viewer-prev aria-label="Previous gallery photo">Previous</button><button type="button" data-viewer-next aria-label="Next gallery photo">Next</button></div></div></dialog>'''

def school_film():
    return section(f'''<div class="section-intro"><div>{kicker("School in motion")}<h2>Come into our community.</h2></div><p>Families coming together. Students taking part. A glimpse of Family Day and the FILSCAP Campus Caravan.</p></div>
    <figure class="school-film"><video class="community-film" playsinline muted loop controls preload="none" poster="/assets/family-day-1600.webp" aria-label="Silent film of Champions Academy Family Day and students at the FILSCAP Campus Caravan" width="1920" height="1080" data-film>
    <source src="/media/champions-school-film-720.mp4" media="(max-width: 700px)" type="video/mp4"><source src="/media/champions-school-film-1080.mp4" type="video/mp4">
    Your browser does not support video. <a href="/media/champions-school-film-1080.mp4">Watch the school film</a>.</video>
    <figcaption><span>Family Day &amp; the FILSCAP Campus Caravan</span><button type="button" class="film-control" hidden>Play film</button></figcaption></figure>''',"film-section")


def life_browser():
    scenes = [
        ("Working together", "Students arranging materials and working through a task together.", "team-problem-solving"),
        ("Celebrations on stage", "Children in costume singing and dancing during United Nations Day.", "classroom-celebration"),
        ("Learning displays", "Students presenting their solar system display.", "learning-displays"),
    ]
    tabs = "".join(f'<button type="button" role="tab" id="life-tab-{i}" aria-controls="life-panel-{i}" aria-selected="{str(not i).lower()}" tabindex="{0 if not i else -1}"><span>{title}</span><small>{copy}</small></button>' for i,(title,copy,key) in enumerate(scenes))
    panels = "".join(f'<div role="tabpanel" id="life-panel-{i}" aria-labelledby="life-tab-{i}" tabindex="0" {"hidden" if i else ""}>{moment_card(key, "(max-width: 700px) 100vw, 60vw")}</div>' for i,(title,copy,key) in enumerate(scenes))
    return f'<div class="life-browser"><div class="life-tabs" role="tablist" aria-label="Explore school life" aria-orientation="vertical" hidden>{tabs}</div><div class="life-panels">{panels}<p class="life-status" role="status"></p></div></div>'


def campus_photos():
    keys = ("grade-one-discovery", "classroom-joy", "team-problem-solving")
    sizes = "(max-width: 700px) 800px, (max-width: 1280px) 1024px, 72vw"
    frames = "".join(
        f'<div class="campus-frame" aria-hidden="{str(bool(i)).lower()}">{photo(key, sizes, not i)}</div>'
        for i, key in enumerate(keys)
    )
    return f'<div class="hero-backdrop">{frames}</div>'


def campus_controls():
    arrow = '<svg aria-hidden="true" width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 12h17M13 5l7 7-7 7"/></svg>'
    return f'''<div class="campus-controls" role="group" aria-label="Campus photos" hidden>
        <span class="campus-credit">Champions school album</span>
        <span class="campus-index" aria-hidden="true"><span>01</span><i></i>03</span>
        <button type="button" aria-label="Previous campus photo">{arrow}</button>
        <button type="button" aria-label="Next campus photo">{arrow}</button>
        <span class="photo-status" role="status"></span>
    </div>'''


def stage_links():
    return '<div class="stage-links wrap">'+''.join(f'<a href="{route}">{photo(p["image"], "80px")}<span><small>{e(p["stage"])}</small>{e(p["name"])}</span></a>' for route,p in PROGRAMS.items())+'</div>'

home = f'''<section class="hero">{campus_photos()}<div class="wrap"><div class="hero-copy">{kicker("San Fernando, La Union")}
<h1><span>Producing</span> <span>Champions</span> <span class="heading-continuation">in Life.</span></h1><p>A Christian school where children grow in faith<br class="desktop-break"> and confidence, from Preschool to Junior High.</p>
<div class="actions">{button("Start Enrollment","/admissions/")}{link("Discover our school","#welcome","hero-discover")}</div></div></div>{campus_controls()}</section>'''
home += stage_links()
home += section(f'''<div class="story-layout" id="welcome"><div class="story-copy">{kicker("The heart of Champions")}<h2>A place to belong.<br><span class="heading-continuation">A world to discover.</span></h2><p class="lead">Champions Academy opened in 2016 with a small group of students in San Fernando, La Union.</p><p>Today, children can start here in Nursery and stay through Grade 10. Teachers and families work together as children learn to read, make friends and take on new responsibilities.</p>{link("Get to know our school","/about/","text-link")}</div><div class="story-collage"><figure class="story-main">{photo("team-problem-solving","(max-width: 700px) 800px, 50vw")}<figcaption>Working together on an integrated activity · SY 2022–2023</figcaption></figure><figure class="story-small">{photo("schoolday-smile","210px")}<figcaption>School days</figcaption></figure></div></div>''',"heart-section")
home += section('<div class="section-intro"><div>'+kicker("Academics")+'<h2>From Nursery<br><span class="heading-continuation">to Grade 10.</span></h2></div><p>Explore what your child will study at each level and find guidance on where to start.</p></div>'+program_cards(),"tint programs-section")
home += school_film()
home += section(f'''<div class="formation"><div>{kicker("Faith at the foundation")}<h2>Growing in knowledge.<br><span class="heading-continuation">Grounded in character.</span></h2><p>Christian values are part of everyday learning. In classrooms and friendships, children practice honoring others, acting with integrity and taking responsibility.</p>{link("Explore our vision & values","/values/","text-link")}</div><ol><li><span>01</span><h3>Faith that guides.</h3><p>A Christ-centered foundation for life and learning.</p></li><li><span>02</span><h3>Curiosity that grows.</h3><p>Space to explore, ask questions and discover.</p></li><li><span>03</span><h3>A community that cares.</h3><p>Parents and teachers, growing together.</p></li></ol></div>''',"formation-section")
home += section('<div class="section-intro"><div>'+kicker("School life")+'<h2>A look inside Champions.</h2></div><p>Explore moments from group activities, stage celebrations and learning displays.</p></div>'+life_browser()+f'<div class="gallery-footer">{button("View the school album","/school-life/","outline")}</div>',"life-section")
page("/", "Producing Champions in Life", "A Christ-centered learning community in San Fernando, La Union, with Preschool, Grade School and Junior High School.", home+invitation(), "campus-joy")

def standard(route, title, intro, category, body, parent=None, image_key="shared-joy"):
    visual = {"/about/":"group-activities", "/faculty/":"school-gathering", "/history/":"school-gathering", "/values/":"classroom-attention", "/preschool/":"classroom-joy", "/grade-school/":"grade-one-experiment", "/junior-high-school/":"practical-learning", "/school-life/":"group-activities"}.get(route)
    top = heading(title,intro,category,parent)
    if visual:
        top = top.replace('<section class="pagehead">','<section class="pagehead illustrated">').replace('<div class="wrap">',f'<div class="pagehead-photo">{photo(visual,"(max-width:700px) 100vw, 45vw",True)}</div><div class="wrap">',1)
    page(route,title,intro,top+body,image_key)

standard("/about/","About Champions Academy","Christian education shaped by faith, active learning, and close partnership with families.","About",
    section(f'''<div class="split"><div><h2>How children learn</h2><p>Children come to school curious and capable. At Champions Academy, they build understanding by asking questions, working together, and connecting what they learn to everyday life.</p>
    <p>Teachers and families share responsibility for helping children develop academic skills and grow in Christian character.</p></div>{photo("classroom-curiosity")}</div>''')+
    section(f'<h2>Get to know the school</h2><div class="actions">{button("Our story","/history/")}{button("Vision, mission & values","/values/","outline")}{button("Leadership & faculty","/faculty/","outline")}</div>',"tint"))

standard("/history/","Our story","From a community outreach to a school serving children from Preschool through Junior High.","About",
    section('''<ol class="timeline"><li><strong>1992</strong><div><h2>San Fernando Christian Community</h2><p>Missionary Timothy Lee Warden and a team of local Christians established the community that gave rise to the school.</p></div></li>
    <li><strong>2004</strong><div><h2>Make Kids Smile Foundation</h2><p>Timothy and Bambi Warden founded the outreach to support children through health, education, and feeding programs.</p></div></li>
    <li><strong>2016</strong><div><h2>Champions Academy opens</h2><p>The school began with a small group of students and grew to offer early education, elementary, and junior high levels.</p></div></li></ol>'''),("About","/about/"))

standard("/values/","Vision, mission & values","The commitments that guide teaching and formation at Champions Academy.","About",
    section(values_pair())+section('''<div class="reading"><h2>Values in our institutional materials</h2>
    <p>Our institutional core values guide a community of faith, learning and care.</p><div class="values-grid"><article><span>01</span><h3>Grace</h3><p>Care and compassion shape how we learn and relate to one another.</p></article><article><span>02</span><h3>Commitment to Growth</h3><p>Learning is a journey of asking, practicing and trying again.</p></article><article><span>03</span><h3>Leadership Reproduction</h3><p>Growing leaders who help others grow.</p></article><article><span>04</span><h3>Excellence</h3><p>Bringing care and commitment to the work before us.</p></article><article><span>05</span><h3>Family</h3><p>A community of parents, teachers and children learning together.</p></article></div><h2>Character in everyday life</h2>
    <p>Our Christian approach to character formation emphasizes Christ-likeness, Honoring, Integrity, Leadership, and Discipline.</p></div>''',"tint"),("About","/about/"))

def faculty_directory():
    if not FACULTY:
        return f'<div class="notice"><h2>Meet the people behind the school</h2><p>Contact the school office for current leadership, administration, and teaching staff information.</p>{button("Contact the school","/contact/")}</div>'
    groups = {}
    for profile in FACULTY:
        groups.setdefault(profile["group"], []).append(profile)
    blocks = []
    for group, profiles in groups.items():
        cards = []
        card_portraits = any((p.get("portrait") or "").startswith("faculty-") for p in profiles)
        for profile in profiles:
            portrait = profile.get("portrait")
            if portrait and portrait.startswith("faculty-"):
                # Supplied portrait cards already contain the person's name and role.
                photo_tag = f'<img class="faculty-card-img" src="/assets/{e(portrait)}" alt="{e(profile["name"])}, {e(profile["role"])}" width="615" height="990" loading="lazy">'
                cards.append(f'<article class="faculty-card">{photo_tag}<h3 class="sr-only">{e(profile["name"])}</h3><p class="sr-only">{e(profile["role"])}</p></article>')
            else:
                photo_tag = f'<img src="/assets/{e(portrait)}" alt="" width="240" height="240" loading="lazy">' if portrait else ""
                cards.append(f'<article>{photo_tag}<h3>{e(profile["name"])}</h3><p>{e(profile["role"])}</p></article>')
        grid_class = "profile-grid profile-cards" if card_portraits else "profile-grid"
        blocks.append(f'<h2>{e(group)}</h2><div class="{grid_class}">{"".join(cards)}</div>')
    return "".join(blocks)

standard("/faculty/","Leadership & faculty","Our educators help children build knowledge, develop character, and practice Christian values.","About",
    section(faculty_directory()),("About","/about/"))
standard("/program/","Academic programs","A Christ-centered education from the first years of school through Junior High.","Academics",
    section('<h2>Explore by school level</h2>'+program_cards())+invitation())
for route,p in PROGRAMS.items():
    items = "".join(f'<article><h3>{e(title)}</h3><p>{e(copy)}</p></article>' for title,copy in p["areas"])
    secondary = {"/preschool/":"classroom-curiosity", "/grade-school/":"grade-one-discovery", "/junior-high-school/":"cooking-together"}[route]
    body = section(f'<div class="program-detail"><figure>{photo(secondary,"(max-width: 700px) 100vw, 55vw",True)}<figcaption class="activity-caption">{e(PHOTO_LIBRARY[secondary]["caption"])}</figcaption></figure><div>{kicker(p["stage"])}<h2>What children learn</h2><div class="area-list">{items}</div></div></div>',p["image"])
    body += section(f'<div class="notice"><h2>Entry guidance</h2><p>{e(p["guidance"])}</p>{button("Start Enrollment","/admissions/?level="+route.strip("/"))} {link("Ask Admissions","mailto:"+EMAIL,"text-link")}</div>',"tint")
    standard(route,p["name"],p["intro"],p["stage"],body,("Academics","/program/"),p["image"])

steps = [
    ("Explore the programs","Find the right school level for your child.","/program/"),
    ("Review requirements","See the published checklist and confirm which documents apply.","/requirements/"),
    ("Complete pre-registration","Complete the school’s original online enrollment application.","/pre-register/"),
    ("Ask about next steps","Contact Admissions for help with placement, documents, or enrollment status.","mailto:"+EMAIL),
]
standard("/admissions/","A new chapter starts here.","Let’s find the right next step for your child. Explore our programs, prepare your documents and begin the school’s enrollment application.","Admissions",
    section('<div class="admissions-choice"><div>'+kicker("01 / Find your place")+'<h2>Where will their<br><span class="heading-continuation">journey begin?</span></h2><p>Choose a school level to see entry guidance and continue.</p></div><div><label for="school-level">Your child’s school level</label><select id="school-level"><option value="">Select a school level</option>'+''.join(f'<option value="{route.strip("/")}">{p["name"]} · {p["stage"]}</option>' for route,p in PROGRAMS.items())+'</select><div id="level-guidance" aria-live="polite">'+''.join(f'<p data-level="{route.strip("/")}" hidden>{e(p["guidance"])} {link("Explore "+p["name"],route)}</p>' for route,p in PROGRAMS.items())+'</div><p>New to Champions or joining us again? Both options are available in the enrollment application.</p></div></div>')+
    section('<div class="section-intro"><div>'+kicker("Your next steps")+'<h2>We’ll take it<br><span class="heading-continuation">one step at a time.</span></h2></div><p>Questions along the way? Our Admissions team can guide you through placement, requirements and the next steps.</p></div><ol class="steps">'+''.join(f'<li><h3>{link(title,route)}</h3><p>{e(copy)}</p></li>' for title,copy,route in steps)+'</ol><div class="actions">'+button("Continue to registration","/pre-register/","registration-link")+link("Ask Admissions","mailto:"+EMAIL,"text-link")+'</div>',"tint"))
title, summary, body, key = PAGES["/admissions/"]
page("/admissions/",title,summary,body+section('''<div class="faq"><h2>A few things you<br><span class="heading-continuation">might be wondering.</span></h2><details><summary>Which school levels do you offer?</summary><p>Champions Academy offers Preschool, Grade School (Grades 1–6) and Junior High School (Grades 7–10). Ask Admissions about placement for your child.</p></details><details><summary>Can returning students use the same application?</summary><p>Yes. The school’s enrollment application has separate New Student and Returning Student options.</p></details><details><summary>Where can I ask about fees and availability?</summary><p>Contact Admissions at <a href="mailto:enroll@champions.edu.ph">enroll@champions.edu.ph</a> or call <a href="tel:+63727002700">(072) 700 2700</a> for current tuition, schedules and grade availability.</p></details><details><summary>What happens after I complete the application?</summary><p>Contact Admissions for guidance on supporting documents, placement and the remaining enrollment steps.</p></details></div>'''),key)
standard("/requirements/","Admission requirements","Use the school’s published checklist to prepare for your child’s application.","Admissions",
    section('<div class="reading"><h2>Document checklist</h2><p>Ask Admissions to confirm the current requirements for your child’s grade and circumstances.</p><ul class="checklist">'+
        ''.join(f'<li><strong>{e(label)}</strong><p>{e(copy)}</p></li>' for label,copy in REQUIREMENTS)+'</ul>'+
        f'<div class="actions">{button("Continue to pre-registration","/pre-register/")}{link("Ask Admissions","mailto:"+EMAIL,"text-link")}</div></div>'),("Admissions","/admissions/"))
standard("/pre-register/","Your Champions journey.","Start with the school’s online application. Choose New Student or Returning Student, then follow the steps in the form.","Student enrollment",
    section(f'''<div class="enrollment-toolbar"><div><h2>Online enrollment</h2><p>Have your child’s learner information and supporting documents ready.</p></div><a class="button outline" href="{e(FORM.replace('&embed=1',''))}" target="_blank" rel="noopener">Open form in a new tab</a></div><iframe id="caEnrollFrame" src="{e(FORM)}" title="Champions Academy student enrollment application" loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe><div class="enrollment-help"><div><h3>Need a hand?</h3><p>If the form does not load, open it in a new tab or contact Admissions.</p></div><div>{link("Review requirements","/requirements/","text-link")}{link("Ask Admissions","mailto:"+EMAIL,"text-link")}</div></div>'''),("Admissions","/admissions/"))

school_gallery = '<div class="gallery-filters" hidden role="group" aria-label="Filter school photographs">' + ''.join(f'<button type="button" data-filter="{label}" aria-pressed="{str(label == "All moments").lower()}">{label}</button>' for label in ["All moments", "Learning", "Together", "Celebrations"]) + '</div><p class="gallery-count" aria-live="polite"></p>'
school_gallery += '<div class="moments-grid all-moments">' + ''.join(moment_card(key) for key in ["grade-one-experiment", "team-problem-solving", "guided-group-work", "grade-one-discovery", "learning-displays", "classroom-celebration", "classroom-joy", "group-activities", "filipino-culture", "learning-demonstration", "practical-learning", "schoolday-smile", "cooking-together", "classroom-attention", "family-day", "classroom-curiosity", "cooking-practice", "campus-joy", "campus-curiosity", "creative-voices", "shared-inspiration", "digital-discovery"]) + '</div>' 
standard("/school-life/","This is life at Champions.","The small discoveries, shared smiles, and moments of courage that make a school community.","Campus & community",
    school_film()+section('<div class="section-intro"><div>'+kicker("Our community, in pictures")+'<h2>Everyday moments.<br><span class="heading-continuation">Lasting meaning.</span></h2></div><p>Explore the photographs. Open a moment to take a closer look.</p></div>'+school_gallery, "life-section")+
    section(f'<div class="social-story"><div>{kicker("Keep in touch")}<h2>There is more<br>to the story.</h2><p>Find more photographs, school videos, and current updates on the official Champions Academy Facebook page.</p>{button("Visit our Facebook page", FACEBOOK)}</div><figure>{photo("school-gathering")}<figcaption>Learning and growing together at Champions Academy.</figcaption></figure></div>',"tint")+invitation(),image_key="joyful-classroom")
def announcements():
    if not ANNOUNCEMENTS:
        return f'<div class="notice"><h2>School updates</h2><p>For current announcements and events, visit the school’s official Facebook page or contact the school office.</p>{button("Visit Champions Academy on Facebook",FACEBOOK)}</div>'
    return "".join(f'<article class="notice"><time datetime="{e(a["date"])}">{e(a["date"])}</time><h2>{e(a["title"])}</h2><p>{e(a["summary"])}</p></article>'
                   for a in sorted(ANNOUNCEMENTS,key=lambda a:a["date"],reverse=True))
standard("/news/","News & events","Announcements and activities from the Champions Academy community.","School life",section(kicker("Latest updates")+announcements(),"news-current"),("School life","/school-life/"))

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
standard("/contact/","Contact Champions Academy","Get in touch with the school office or find the campus in Santiago Norte.","Contact",
    section(f'''<div class="split"><div><h2>School office</h2><address>{e(ADDRESS)}</address>
    <p>Monday–Friday, 8:00 AM–4:00 PM</p>
    <p>{link("(072) 700 2700","tel:+63727002700","text-link")}<br>{link("0976 111 0320","tel:+639761110320","text-link")}</p>
    <div class="actions">{button("Get directions",MAP)}{link("Ask Admissions","mailto:"+EMAIL,"text-link")}</div></div>{photo("school-gathering")}</div>''')+
    section('<h2>Email directory</h2><dl class="directory">'+''.join(f'<div><dt>{label}</dt><dd>{link(email,"mailto:"+email)}</dd></div>' for label,email in directory)+'</dl>',"tint"),image_key="learning-together")

standard("/privacy/","Website & registration privacy","Information for parents and guardians using this website and the school’s pre-registration link.","For families",
    section(f'''<div class="reading"><h2>Public website</h2><p>The public pages use no analytics scripts. The registration page loads the school’s separate enrollment application. Contact links open your phone or email application.</p>
    <h2>Online enrollment application</h2><p>The registration page embeds the school’s existing enrollment application, hosted on Google Apps Script. Learner information is submitted to that application. This public website does not create a separate student database. Review the school’s notice before entering information and contact Admissions about access, use and retention.</p>
    <h2>Questions about learner information</h2><p>Parents and guardians can contact the school at {link("info@champions.edu.ph","mailto:info@champions.edu.ph")} for its current privacy notice and guidance on access or correction requests.</p></div>'''))
standard("/summer-class/","Summer classes","Ask the school about current summer offerings and registration dates.","Programs",
    section(f'<div class="notice"><h2>Check availability</h2><p>Contact Admissions to confirm whether a summer program is open and which age groups it serves.</p>{button("Ask Admissions","mailto:"+EMAIL)}</div>'))

REDIRECTS = {
    "/home/gradeschool/": "/grade-school/",
    "/home/": "/",
    "/blog/": "/news/",
    "/blog/2017/10/18/quick-preview-of-the-nursery-class/": "/preschool/",
}
def document(path, title, summary, body, key, missing=False):
    canonical = ORIGIN+path
    full_title = f"{title} | Champions Academy"
    meta = '<meta name="robots" content="noindex">' if missing else f'<link rel="canonical" href="{e(canonical)}">'
    schema = {"@context":"https://schema.org","@type":"School","name":NAME,"url":ORIGIN+"/",
              "address":{"@type":"PostalAddress","streetAddress":"F. Ortega Highway, Santiago Norte","addressLocality":"City of San Fernando","addressRegion":"La Union","addressCountry":"PH"},
              "logo":ORIGIN+"/assets/crest.png","telephone":"+63 72 700 2700","sameAs":[FACEBOOK,INSTAGRAM]}
    return f'''<!doctype html><html lang="en-PH"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(full_title)}</title>
<meta name="description" content="{e(summary)}">{meta}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{e(full_title)}"><meta property="og:description" content="{e(summary)}">
<meta property="og:url" content="{e(canonical)}"><meta property="og:image" content="{e(ORIGIN)}/social/champions-academy-v2.jpg">
<meta property="og:image:secure_url" content="{e(ORIGIN)}/social/champions-academy-v2.jpg"><meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Champions Academy, San Fernando, La Union, with students from the school community">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(full_title)}"><meta name="twitter:description" content="{e(summary)}"><meta name="twitter:image" content="{e(ORIGIN)}/social/champions-academy-v2.jpg">
<link rel="preload" href="/fonts/newsreader-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/assets/crest.png"><link rel="stylesheet" href="/styles.css?v=faculty-cards-1">
<script type="application/ld+json">{json.dumps(schema)}</script><script src="/navigation.js?v=action-photos-1" defer></script>
</head><body class="route-{e(path.strip("/").replace("/","-") or "home")}"><div class="page-curtain" aria-hidden="true"></div>{header(path)}<main id="main" tabindex="-1">{body}</main>{footer()}{photo_viewer() if 'photo-open' in body else ''}</body></html>'''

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
    (DIST/"robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {ORIGIN}/sitemap.xml\n")
    print(f"Built {len(PAGES)} routes and a 404 page in {DIST}")

if __name__ == "__main__":
    build()
