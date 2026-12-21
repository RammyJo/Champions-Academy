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
ORIGIN = os.environ.get("SITE_ORIGIN", "https://champions.edu.ph").rstrip("/")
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
    return f'''<footer class="footer"><div class="wrap footer-signature"><span>Champions Academy</span><a href="/contact/">San Fernando, La Union <span aria-hidden="true">↗</span></a></div><div class="wrap footer-grid">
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
    return section(f'''{kicker("Admissions")}<h2>Enrolling at<br>Champions Academy.</h2>
    <p>Explore the requirements, begin an application or speak with Admissions about your child’s school level.</p>
    <div class="actions">{button("Start Enrollment","/admissions/")}{button("View requirements","/requirements/","outline light")}{link("Contact Admissions →","mailto:"+EMAIL,"text-link")}</div>''',"invite")

def gallery():
    choices = ["finding-voice", "bright-smile", "digital-discovery", "shared-joy", "little-discoveries", "teachers-together"]
    return '<div class="moments-grid">' + ''.join(moment_card(key) for key in choices) + '</div>'


def moment_card(key):
    record = PHOTO_LIBRARY[key]
    href = f'/assets/{key}-{record["widths"][-1]}.webp'
    return f'''<figure class="moment-card" data-category="{record['category']}">
    <a class="photo-open" href="{href}" data-caption="{e(record['caption'])}" data-source="{e(record['source'])}" aria-label="View photo: {e(record['caption'])}">
    {photo(key, '(max-width: 600px) 46vw, (max-width: 940px) 30vw, 330px')}<span class="photo-enlarge" aria-hidden="true">View photo</span></a>
    <figcaption><span>{e(record['category'])}</span>{e(record['caption'])}</figcaption></figure>'''


def photo_viewer():
    return '''<dialog class="photo-dialog" aria-labelledby="viewer-caption"><div class="viewer-toolbar"><span>Life at Champions</span><button type="button" data-viewer-close>Close</button></div>
    <div class="viewer-image"><img alt="" id="viewer-image"></div><div class="viewer-bottom"><div><p id="viewer-caption"></p><a id="viewer-source" href="https://www.facebook.com/sfchampionsacademy">View photo source</a></div>
    <div class="viewer-navigation"><button type="button" data-viewer-prev aria-label="Previous gallery photo">Previous</button><button type="button" data-viewer-next aria-label="Next gallery photo">Next</button></div></div></dialog>'''

home = f'''<section class="opening wrap"><div class="masthead"><h1>Champions<span>Academy</span></h1><div class="masthead-note"><img src="/assets/crest.png" alt="" width="56" height="68"><span>San Fernando, La Union</span><p>A Christian education.<br>Preschool to Grade 10.</p></div></div><div class="opening-grid"><figure class="opening-photo">{photo("campus-joy","(max-width:700px) 100vw, 75vw",True)}<figcaption>Life at Champions Academy<span>Campus Caravan / Photo by FILSCAP</span></figcaption></figure><div class="opening-aside"><div class="purpose-heading"><p class="eyebrow">Our purpose</p><span>Est. 2016</span></div><p class="opening-statement">Producing<br>champions<br>in life.</p><p>Learning, Christian character and a close partnership with families.</p>{link("Start Enrollment","/admissions/","editorial-link")}<a class="opening-scroll" href="#school">Explore the school <span aria-hidden="true">↓</span></a></div></div></section>'''
home += section(f'''<div class="school-introduction" id="school"><p class="eyebrow">01 / Our school</p><h2>A Christian school<br>in La Union.</h2><div><p>Champions Academy is a Christian school in San Fernando, La Union. Children learn through questions, exploration and working together.</p><p>Teachers and parents share in their education, helping them build knowledge and practice Christian values in everyday life.</p>{link("About Champions Academy","/about/","editorial-link")}</div></div>''',"school-intro-section")
home += section('<div class="program-heading"><p class="eyebrow">02 / Academics</p><h2>Academic programs.</h2></div><div class="academic-rows">'+''.join(f'<a class="academic-row" href="{route}"><span class="academic-number">0{index+1}</span><h3>{e(p["name"])}</h3><div><span>{e(p["stage"])}</span><p>{e(p["intro"])}</p></div>{photo(p["image"],"(max-width:700px) 120px, 200px")}<span class="row-arrow" aria-hidden="true">↗</span></a>' for index,(route,p) in enumerate(PROGRAMS.items()))+'</div>',"academic-section")
home += section(f'''<div class="school-vision"><div class="vision-label"><img src="/assets/crest.png" alt="" width="70" height="84">{kicker("The Champions vision")}</div><blockquote>“{e(VISION.split(". ")[0]+".")}”</blockquote><div class="vision-link">{link("Our vision, mission & values","/values/","editorial-link")}</div></div>''',"vision-section")
home += section(f'''<div class="campus-feature"><div><p class="eyebrow">03 / School life</p><h2>Music on campus.</h2><p>The Campus Caravan brought music and songwriting to Champions Academy, with Josh Buizon sharing his experience with students.</p><p>See more of the people, activities and everyday life of our school.</p>{link("Explore school life","/school-life/","editorial-link")}</div><figure>{photo("creative-voices","(max-width:700px) 100vw, 60vw")}<figcaption>FILSCAP Campus Caravan at Champions Academy. Photo by FILSCAP.</figcaption></figure></div>''',"campus-section")
home += section(f'''<div class="community-heading"><p class="eyebrow">04 / Community</p><h2>The school community.</h2>{link("View school photographs","/school-life/","editorial-link")}</div><div class="community-images"><figure>{photo("welcome-wave","(max-width:700px) 80vw, 35vw")}<figcaption>Welcoming pupils at the class opening.</figcaption></figure><figure>{photo("campus-curiosity","(max-width:700px) 100vw, 60vw")}<figcaption>Students at the Campus Caravan. Photo by FILSCAP.</figcaption></figure></div>''',"community-section")
page("/", "Producing Champions in Life", "Christian education in San Fernando, La Union. Preschool, Grade School and Junior High School at Champions Academy.", home+invitation(), "campus-joy")

def standard(route, title, intro, category, body, parent=None, image_key="shared-joy"):
    visual = {"/about/":"learning-together", "/faculty/":"teachers-together", "/history/":"classroom-welcome", "/values/":"shared-joy", "/preschool/":"little-discoveries", "/grade-school/":"digital-discovery", "/junior-high-school/":"teachers-together", "/school-life/":"classmates"}.get(route)
    top = heading(title,intro,category,parent)
    if visual:
        top = top.replace('<section class="pagehead">','<section class="pagehead illustrated">').replace('<div class="wrap">',f'<div class="pagehead-photo">{photo(visual,"(max-width:700px) 100vw, 45vw",True)}</div><div class="wrap">',1)
    page(route,title,intro,top+body,image_key)

standard("/about/","About Champions Academy","Christian education shaped by faith, active learning, and close partnership with families.","About",
    section(f'''<div class="split"><div><h2>How children learn</h2><p>Children come to school curious and capable. At Champions Academy, they build understanding by asking questions, working together, and connecting what they learn to everyday life.</p>
    <p>Teachers and families share responsibility for helping children develop academic skills and grow in Christian character.</p></div>{photo("joyful-classroom")}</div>''')+
    section(f'<h2>Get to know the school</h2><div class="actions">{button("Our story","/history/")}{button("Vision, mission & values","/values/","outline")}{button("Leadership & faculty","/faculty/","outline")}</div>',"tint"))

standard("/history/","Our story","From a community outreach to a school serving children from Preschool through Junior High.","About",
    section('''<ol class="timeline"><li><strong>1992</strong><div><h2>San Fernando Christian Community</h2><p>Missionary Timothy Lee Warden and a team of local Christians established the community that gave rise to the school.</p></div></li>
    <li><strong>2004</strong><div><h2>Make Kids Smile Foundation</h2><p>Timothy and Bambi Warden founded the outreach to support children through health, education, and feeding programs.</p></div></li>
    <li><strong>2016</strong><div><h2>Champions Academy opens</h2><p>The school began with a small group of students and grew to offer early education, elementary, and junior high levels.</p></div></li></ol>'''),("About","/about/"))

standard("/values/","Vision, mission & values","The commitments that guide teaching and formation at Champions Academy.","About",
    section(values_pair())+section('''<div class="reading"><h2>Our values</h2>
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
        for profile in profiles:
            portrait = profile.get("portrait")
            photo_tag = f'<img src="/assets/{e(portrait)}" alt="" width="240" height="240" loading="lazy">' if portrait else ""
            cards.append(f'<article>{photo_tag}<h3>{e(profile["name"])}</h3><p>{e(profile["role"])}</p></article>')
        blocks.append(f'<h2>{e(group)}</h2><div class="profile-grid">{"".join(cards)}</div>')
    return "".join(blocks)

standard("/faculty/","Leadership & faculty","Our educators help children build knowledge, develop character, and practice Christian values.","About",
    section(faculty_directory()),("About","/about/"))
standard("/program/","Academic programs","A Christ-centered education from the first years of school through Junior High.","Academics",
    section('<h2>Explore by school level</h2>'+program_cards())+invitation())
for route,p in PROGRAMS.items():
    items = "".join(f'<article><h3>{e(title)}</h3><p>{e(copy)}</p></article>' for title,copy in p["areas"])
    secondary = {"/preschool/":"joyful-classroom", "/grade-school/":"screen-skills", "/junior-high-school/":"shared-joy"}[route]
    body = section(f'<div class="program-detail"><figure>{photo(secondary,"(max-width: 700px) 100vw, 55vw",True)}</figure><div>{kicker(p["stage"])}<h2>What children learn</h2><div class="area-list">{items}</div></div></div>',p["image"])
    body += section(f'<div class="notice"><h2>Entry guidance</h2><p>{e(p["guidance"])}</p>{button("Start Enrollment","/admissions/?level="+route.strip("/"))} {link("Ask Admissions →","mailto:"+EMAIL,"text-link")}</div>',"tint")
    standard(route,p["name"],p["intro"],p["stage"],body,("Academics","/program/"),p["image"])

steps = [
    ("Explore the programs","Find the right school level for your child.","/program/"),
    ("Review requirements","See the published checklist and confirm which documents apply.","/requirements/"),
    ("Complete pre-registration","Complete the school’s original online enrollment application.","/pre-register/"),
    ("Ask about next steps","Contact Admissions for help with placement, documents, or enrollment status.","mailto:"+EMAIL),
]
standard("/admissions/","Admissions","School levels, requirements and the steps to apply to Champions Academy.","Admissions",
    section('<div class="admissions-choice"><div>'+kicker("01 / Find your place")+'<h2>Choose a school level.</h2><p>Choose a school level to see entry guidance and continue.</p></div><div><label for="school-level">Your child’s school level</label><select id="school-level"><option value="">Select a school level</option>'+''.join(f'<option value="{route.strip("/")}">{p["name"]} · {p["stage"]}</option>' for route,p in PROGRAMS.items())+'</select><div id="level-guidance" aria-live="polite">'+''.join(f'<p data-level="{route.strip("/")}" hidden>{e(p["guidance"])} {link("Explore "+p["name"],route)}</p>' for route,p in PROGRAMS.items())+'</div><p>New to Champions or joining us again? Both options are available in the enrollment application.</p></div></div>')+
    section('<div class="section-intro"><div>'+kicker("Your next steps")+'<h2>The application process.</h2></div><p>Questions along the way? Our Admissions team can guide you through placement, requirements and the next steps.</p></div><ol class="steps">'+''.join(f'<li><h3>{link(title,route)}</h3><p>{e(copy)}</p></li>' for title,copy,route in steps)+'</ol><div class="actions">'+button("Continue to registration","/pre-register/","registration-link")+link("Ask Admissions →","mailto:"+EMAIL,"text-link")+'</div>',"tint"))
title, summary, body, key = PAGES["/admissions/"]
page("/admissions/",title,summary,body+section('''<div class="faq"><h2>Questions about admissions.</h2><details><summary>Which school levels do you offer?</summary><p>Champions Academy offers Preschool, Grade School (Grades 1–6) and Junior High School (Grades 7–10). Ask Admissions about placement for your child.</p></details><details><summary>Can returning students use the same application?</summary><p>Yes. The school’s enrollment application has separate New Student and Returning Student options.</p></details><details><summary>Where can I ask about fees and availability?</summary><p>Contact Admissions at <a href="mailto:enroll@champions.edu.ph">enroll@champions.edu.ph</a> or call <a href="tel:+63727002700">(072) 700 2700</a> for current tuition, schedules and grade availability.</p></details><details><summary>What happens after I complete the application?</summary><p>Contact Admissions for guidance on supporting documents, placement and the remaining enrollment steps.</p></details></div>'''),key)
standard("/requirements/","Admission requirements","Use the school’s published checklist to prepare for your child’s application.","Admissions",
    section('<div class="reading"><h2>Document checklist</h2><p>Ask Admissions to confirm the current requirements for your child’s grade and circumstances.</p><ul class="checklist">'+
        ''.join(f'<li><strong>{e(label)}</strong><p>{e(copy)}</p></li>' for label,copy in REQUIREMENTS)+'</ul>'+
        f'<div class="actions">{button("Continue to pre-registration","/pre-register/")}{link("Ask Admissions","mailto:"+EMAIL,"text-link")}</div></div>'),("Admissions","/admissions/"))
standard("/pre-register/","Student enrollment","Start with the school’s online application. Choose New Student or Returning Student, then follow the steps in the form.","Student enrollment",
    section(f'''<div class="enrollment-toolbar"><div><h2>Online enrollment</h2><p>Have your child’s learner information and supporting documents ready.</p></div><a class="button outline" href="{e(FORM.replace('&embed=1',''))}" target="_blank" rel="noopener">Open form in a new tab ↗</a></div><iframe id="caEnrollFrame" src="{e(FORM)}" title="Champions Academy student enrollment application" loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe><div class="enrollment-help"><div><h3>Need a hand?</h3><p>If the form does not load, open it in a new tab or contact Admissions.</p></div><div>{link("Review requirements","/requirements/","text-link")}{link("Ask Admissions →","mailto:"+EMAIL,"text-link")}</div></div>'''),("Admissions","/admissions/"))

school_gallery = '<div class="gallery-filters" hidden role="group" aria-label="Filter school photographs">' + ''.join(f'<button type="button" data-filter="{label}" aria-pressed="{str(label == "All moments").lower()}">{label}</button>' for label in ["All moments", "Learning", "Together"]) + '</div><p class="gallery-count" aria-live="polite"></p>'
school_gallery += '<div class="moments-grid all-moments">' + ''.join(moment_card(key) for key in ["finding-voice", "bright-smile", "little-discoveries", "shared-joy", "digital-discovery", "teachers-together", "joyful-classroom", "screen-skills", "storytelling", "classmates", "learning-together", "classroom-welcome", "campus-joy", "campus-curiosity", "creative-voices", "shared-inspiration", "welcome-wave"]) + '</div>'
standard("/school-life/","School life","Classrooms, activities and the Champions Academy community.","Campus & community",
    section('<div class="section-intro"><div>'+kicker("Our community, in pictures")+'<h2>School photographs.</h2></div><p>Explore the photographs. Open a moment to take a closer look.</p></div>'+school_gallery, "life-section")+
    section(f'<div class="social-story"><div>{kicker("Keep in touch")}<h2>News from the school.</h2><p>Find more photographs, school videos, and current updates on the official Champions Academy Facebook page.</p>{button("Visit our Facebook page", FACEBOOK)}</div><figure>{photo("learning-together")}<figcaption>Learning and growing together at Champions Academy.</figcaption></figure></div>',"tint")+invitation(),image_key="joyful-classroom")
def announcements():
    if not ANNOUNCEMENTS:
        return f'<div class="notice"><h2>School updates</h2><p>For current announcements and events, visit the school’s official Facebook page or contact the school office.</p>{button("Visit Champions Academy on Facebook ↗",FACEBOOK)}</div>'
    return "".join(f'<article class="notice"><time datetime="{e(a["date"])}">{e(a["date"])}</time><h2>{e(a["title"])}</h2><p>{e(a["summary"])}</p></article>'
                   for a in sorted(ANNOUNCEMENTS,key=lambda a:a["date"],reverse=True))
standard("/news/","News & events","Announcements and activities from the Champions Academy community.","School life",section(kicker("Latest updates")+announcements(),"news-current"),("School life","/school-life/"))

archive_entries = []
for date, slug, title, summary in ARCHIVE:
    route = "/blog/" + date.replace("-", "/") + "/" + slug + "/"
    standard(route,title,summary,"From the 2017 archive",section(link("Back to the news archive →","/news/#archive","text-link")),("News & events","/news/"))
    archive_entries.append(f'<li><time datetime="{date}">{date}</time>{link(title+" →",route)}</li>')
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
    <div class="actions">{button("Get directions ↗",MAP)}{link("Ask Admissions →","mailto:"+EMAIL,"text-link")}</div></div>{photo("learning-together")}</div>''')+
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
<meta property="og:url" content="{e(canonical)}"><meta property="og:image" content="{e(ORIGIN)}/assets/{key}-{PHOTO_LIBRARY[key]['widths'][-1]}.webp">
<link rel="icon" href="/assets/crest.png"><link rel="stylesheet" href="/styles.css?v=school-4">
<script type="application/ld+json">{json.dumps(schema)}</script><script src="/navigation.js?v=photos-2" defer></script>
</head><body class="route-{e(path.strip("/").replace("/","-") or "home")}">{header(path)}<main id="main" tabindex="-1">{body}</main>{footer()}{photo_viewer() if 'photo-open' in body else ''}</body></html>'''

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
