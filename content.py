"""School copy and links. See HANDOVER.md for provenance and review gates."""
NAME = "Champions Academy"
ADDRESS = "F. Ortega Highway, Santiago Norte, City of San Fernando, La Union, Philippines"
EMAIL = "enroll@champions.edu.ph"
FORM = "https://script.google.com/a/champions.edu.ph/macros/s/AKfycbyKvHeB0bdtAdFY-QrRCU-eZRo2Gtk697IOFGXg2cb8DnLm74lR5vjHbVYP5ToumoMR/exec?mode=enroll&embed=1"
FACEBOOK = "https://www.facebook.com/sfchampionsacademy"
INSTAGRAM = "https://www.instagram.com/championsacademy.ph"
MAP = "https://www.google.com/maps?cid=10628483174156427098"
VISION = "An excellent school of influence producing champions in life. A cutting-edge learning hub for global champions."
MISSION = "To honor God and deliver all His benefits by building a solid foundation for children and equip them with life skills to become champions in life."

PROGRAMS = {
    "/preschool/": {
        "name": "Preschool", "stage": "Nursery & Kindergarten", "image": "preschool-full",
        "intro": "Young children learn by asking questions, trying things for themselves, and discovering what they can do together.",
        "areas": [
            ("Explore and create", "Children make sense of their world through hands-on discovery, movement, and creative expression."),
            ("Build early skills", "Language, literacy, and numeracy grow through activities that connect ideas to everyday experiences."),
            ("Learn alongside others", "Children practice expressing feelings, listening to others, and becoming more confident in a group."),
        ],
        "guidance": "Published guidance lists Nursery at age 4 and Kindergarten at age 5. Ask Admissions to confirm cut-off dates and placement for your child.",
    },
    "/grade-school/": {
        "name": "Grade School", "stage": "Grades 1–6", "image": "grade-one-full",
        "intro": "Children build strong academic foundations and practice applying Christian values in their relationships and everyday choices.",
        "areas": [
            ("Read, reason, and communicate", "Learners develop comprehension and numeracy, explain what they think, and work through problems with others."),
            ("Practice faith in daily life", "Bible study supports the development of humility, discipline, and a Christ-like attitude."),
            ("Keep families involved", "Parents and teachers communicate about learning and help children develop habits they can use at school and at home."),
        ],
        "guidance": "Contact Admissions for grade placement and the current document checklist.",
    },
    "/junior-high-school/": {
        "name": "Junior High School", "stage": "Grades 7–10", "image": "schoolbooks-full",
        "intro": "Students deepen their faith, learn to think critically, and take greater responsibility for their work as they prepare for further education.",
        "areas": [
            ("Academic development", "Students apply foundational skills to more complex questions and practice explaining and evaluating ideas."),
            ("Christian character and leadership", "Students explore how their faith shapes choices, relationships, and responsibility to others."),
            ("Digital competencies", "Students build computer literacy and practice using digital tools in support of their learning."),
        ],
        "guidance": "Ask Admissions about current grade availability and the records needed for placement.",
    },
}


REQUIREMENTS = [
    ("Online registration form", "Complete the school’s online enrollment application using the registration page."),
    ("PSA birth certificate", "Prepare a photocopy."),
    ("Form 138 or report card", "Ask Admissions which school records are needed for your child’s entry level."),
    ("Medical certificate", "The published list specifies a photocopy for face-to-face learning. Confirm whether it applies."),
    ("Long white folder", "Prepare a folder with a fastener."),
    ("Two 2 × 2 ID photos", "Confirm the current photo specifications with Admissions."),
]

# Publish dated announcements after the school approves their copy.
# Each entry needs date (YYYY-MM-DD), title and summary.
ANNOUNCEMENTS = []

# Staff profiles supplied by the school as portrait cards (static/assets/faculty-*.webp).
# Each entry needs group, name and role, and can include a local portrait filename.
FACULTY = [
    {"group": "leadership", "name": "Timothy L. Warden", "role": "President", "portrait": "faculty-timothy-l-warden.webp"},
    {"group": "leadership", "name": "Bernardilynn F. Warden", "role": "Principal", "portrait": "faculty-bernardilynn-f-warden.png"},
    {"group": "administration", "name": "Janine U. Munar", "role": "Administrator", "portrait": "faculty-janine-u-munar.webp"},
    {"group": "administration", "name": "Roxanne Jane Fontanilla", "role": "Admin Assistant", "portrait": "faculty-roxanne-jane-fontanilla.webp"},
    {"group": "administration", "name": "Rhudalyn Bumachi", "role": "Registrar", "portrait": "faculty-rhudalyn-bumachi.webp"},
    {"group": "security", "name": "Justin Carlo R. Miranda", "role": "Security", "portrait": "faculty-justin-carlo-r-miranda.webp"},
    {"group": "teachers", "name": "Reynald Acosta", "role": "Teacher", "portrait": "faculty-reynald-acosta.webp"},
    {"group": "teachers", "name": "Darling Joy G. Martinez", "role": "Teacher", "portrait": "faculty-darling-joy-g-martinez.webp"},
    {"group": "teachers", "name": "Charles Oribello", "role": "Teacher", "portrait": "faculty-charles-oribello.webp"},
    {"group": "teachers", "name": "Jeremy N. Ablao", "role": "Teacher", "portrait": "faculty-jeremy-n-ablao.webp"},
    {"group": "teachers", "name": "Krystle Bernadette Flores", "role": "Teacher", "portrait": "faculty-krystle-bernadette-flores.webp"},
    {"group": "teachers", "name": "Dianne V. Ventura", "role": "Teacher", "portrait": "faculty-dianne-v-ventura.webp"},
    {"group": "teachers", "name": "Kim Aldrin P. Navarro", "role": "Teacher", "portrait": "faculty-kim-aldrin-p-navarro.webp"},
    {"group": "teachers", "name": "Rose Marie E. Judan", "role": "Teacher", "portrait": "faculty-rose-marie-e-judan.webp"},
    {"group": "teachers", "name": "Mary Grace Corpuz", "role": "Teacher", "portrait": "faculty-mary-grace-corpuz.webp"},
    {"group": "teachers", "name": "Van Joshua O. Navarro", "role": "Teacher", "portrait": "faculty-van-joshua-o-navarro.webp"},
    {"group": "teachers", "name": "Frances Jay C. Pascual", "role": "Teacher", "portrait": "faculty-frances-jay-c-pascual.webp"},
    {"group": "teachers", "name": "Frances Elaine C. Bognot", "role": "Teacher", "portrait": "faculty-frances-elaine-c-bognot.webp"},
    {"group": "teachers", "name": "Kurt Justin Liyo", "role": "Teacher", "portrait": "faculty-kurt-justin-liyo.webp"},
    {"group": "teachers", "name": "Nezhie L. De Paz", "role": "Teacher", "portrait": "faculty-nezhie-l-de-paz.webp"},
    {"group": "teachers", "name": "Gerether Fernandez Aguilar", "role": "Teacher", "portrait": "faculty-gerether-fernandez-aguilar.webp"},
    {"group": "teachers", "name": "Catherine G. Apilado", "role": "Teacher", "portrait": "faculty-catherine-g-apilado.webp"},
    {"group": "teachers", "name": "Daniela Ventura", "role": "Teacher", "portrait": "faculty-daniela-ventura.webp"},
    {"group": "teachers", "name": "Sarah Grace Lozano", "role": "Teacher", "portrait": "faculty-sarah-grace-lozano.webp"},
]

ARCHIVE = [
    ("2017-12-28", "learning-spaces-converted-space-for-learning", "Learning spaces", "The school described how it arranged preschool learning spaces to encourage exploration, hands-on work, and collaborative play."),
    ("2017-12-07", "champion-families-in-champions-academy-a-special-united-nations-celebration", "A United Nations celebration", "Families supported a school celebration with costumes, student presentations, and food representing different countries."),
    ("2017-10-18", "benchmarking-trip-to-make-things-better", "A school learning visit", "School leaders visited Life College in Palawan and reflected on staff collaboration, teacher development, and parent communication."),
]

