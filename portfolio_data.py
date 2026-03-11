from __future__ import annotations

from collections import Counter
from dataclasses import dataclass


@dataclass(frozen=True)
class ExperienceItem:
    role: str
    company: str
    location: str
    period: str
    highlights: tuple[str, ...]


@dataclass(frozen=True)
class ProjectItem:
    name: str
    subtitle: str
    highlights: tuple[str, ...]
    tech_stack: tuple[str, ...]


@dataclass(frozen=True)
class AwardItem:
    title: str
    event: str
    date: str


@dataclass(frozen=True)
class LeadershipItem:
    role: str
    organization: str
    period: str


NAME = "Manav Arya Singh"
SUBTITLE = "AI Engineer | Full-Stack Developer | BITS Pilani Dubai"
LOCATION = "Dubai, UAE"
EMAIL = "smanavarya@gmail.com"
GITHUB_URL = "https://github.com/Manavarya09"
GITHUB_HANDLE = "Manavarya09"
LINKEDIN_URL = "https://www.linkedin.com/in/manav-arya-singh-3579b4291/"
LINKEDIN_HANDLE = "manav-arya-singh-3579b4291"
PORTFOLIO_URL = "https://manavaryasingh.com/"
RESUME_LABEL = "B.E. Computer Science - BITS Pilani Dubai"

SUMMARY = (
    "Product-focused engineer blending full-stack development, AI systems, and UI/UX "
    "design. Built event platforms, educational systems, mobile apps, and real-time "
    "consumer products across web, mobile, and startup environments."
)

_LEGACY_PORTRAIT_PLACEHOLDER = """
+--------------------------------------+
|                                      |
|           ASCII PORTRAIT             |
|                                      |
|        reserved for Manav's          |
|         30-40 line face art          |
|                                      |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|     ................................ |
|                                      |
|   Drop in a large monochrome render  |
|   here when the final portrait is    |
|   ready for the SSH splash screen.   |
|                                      |
+--------------------------------------+
""".strip("\n")

PORTRAIT_PLACEHOLDER = """
=+=+=======================-==----:::::--=+:*+**#%+@===------------================-------------====
=========================-------::::=#*#*##%##*##**+##+*++==------====================-----------===
=+=========================-----#####%%%@@%#%%#%%%#*#*%*###===----=====================---------====
=========================------%@@@@@@%%%%%#%%%#@@%%#%%%%%#%%-------=========-=========----------===
=======================------=@@@@@@@@%@@@@@@@@@%@%@%%#@@#%*#+=--=-==-=====-------=======---------==
=======================-----+@@#@@@@@@#@@@%@@@@@@%#@@##@@%%%%**-----=-=====----------------------=-=
=======================----@@@@@@@@@@%@@@#@@@@@@@@@@@@%@@@@%%%*--------====-----------------------==
=====================-=--=@@@@@@@@@@@@@@@@@@@@#%@%%###%@%%@%%*=------======----------------------=-=
===============-===-===---@@@@@@@@@@@%@@@@%@%#%+=+=+====*@@%#=----=---=-===----------------------=-=
=====================-----@@@@@@@@@@@@@%#*++=======-=----#@%*-----------===-----------------------==
====================-------#@@@@@@@@@@@*++====--------=-=+@-------------===---------------------====
================-=---------@@@@@@@@@@%#**++=*++=--=+=::=+**@---------======----------------------===
==============----=----------@@@@@@@@#@@#*==-:=+@@==+#-=+---------------==-----------------------==-
===============-=-------------@@@@@@@##++#+%-=*#*=-==++==----------------=---:-------------------==-
==============--=--------------:@%%@%#*@++++=++@+=-:*-=--*--------------==-----------------------=--
========-=---=------------------%#@@@#*+@==-=@*+=+=----------------------=---:--------------------=-
=========---=--------------------#%#@%#**+=---=**+=====+=-=--------------=------------------------==
=======-=------=--------------:---%*#@%##*===+*+=======++-=---------------=------------------------=
======-----------------------::-:-:##@@%**++==+%++::-+====+--------------=--::---------------------=
======------------------------:::--:-%@@%**========----=+=+--------------=--------------------------
=====------------------------::::::::+%@@%**+*++===-===+*+:--------------=--::---------------------=
=-==-----------------------:-:-:::-:::#%@@@@@%#*+=====+#-:------------------:::-------------------==
===------------------------:::::::::::@*@%@@@@@@%@@#%@=-----------------==---:--------------------==
=-----------------------------::::::=@@@@#=+*****+===---:----------------=---:-------:------------==
=---------------------------:::-:::#%%*@@@@@=--====----@#----------------=--:::------------------=--
=-----------------------:-::::::::****%*@@@@@@@=-===---@@@::----------------:::--------------------=
---------------------:-:-:::::*###%++**#*@@@@@@@@@===-=@@@@:-------------=--::-:------------------=-
------------------------::**#*#####++++**+@@@@@@@@%##--@@@%*:---------------::::----:-:----------=-=
-------------------:-:=****##*#######++*+#*@@@@@@@#@@@@#@@@@%==-------------::::---:--:------------=
----------------=%#########*#*###*****#*****%@@@@@@@@@@#@@@@@==+===---------::::--:::::-----------==
----------:----@@%%%%######**********#++*+**+@@@@@@@@@@@@+@*@#==+==++--------:::----:::-----------==
-----------:--%@@@%%%##**#*+++**+++++*%+++++++#%%@@%%@@@@++#+*@=+:=++*-------::::-:::::------------=
---------:---:@@@@@%%#*****++*+*++++++*%=++=+++####*##**#@**+++@===++*-------:::::-::::-:---------==
---------:---%@@@@%%%##**+*+++*++++=++++@=====+=#**#*****@@**+++@===+++-----:::---:::::-----------==
-----------::@@@@@@@*#*#**+*++*++++==++++@=====+=******++++***+++@===++-----:::-::::::::--------=-==
-----------::@@@@@%##%##**+****+++++++++==*======-****+**+%+++*+++@===+-----::::::::::::---------===
----------:::@@@@##%%#####*=#**++++++++====%--=--=#*+**+*++***#++++%==*----::::::::::::::---------==
----------::=@@@#%%###******%#*++=+++++++++=+=---==**+**++++*+**+++*+=+----:::::::::.::::-------====
-------:--::%@%#%%##***++++*+%*+===+++*++++=====-==+*****+**+++*++++@==----::-:::::...:::-------====
--------::::@#%@%###******++*@#+===+**+++++====-===-***+*++@++**+++**+=+=-------:::....:-:------====
---------:::=@%###****#***+++#%*+++**++*+++*+=#=====*++++++%++***+++**=+---------:::...::-------====
--------::-:@%%%####*****+++##%*++**+++++****++=====-*++++++*#+**+++*#=+---------:::...::-------====
-----------:%%%###*****++*##*##**+*+++++*#**#**+=+===##+++++**++#*++*%=+----------::..::-------=-===
----------::%%%%###****###**+*#****++++**##***++%====##*++++*++++*+**@++----------:::::--------=====
------------%%%%##***#*#*++=+@#***++++*#*###**+++==++=#+*+**@*++**+#*@++----------:::::::-------====
------------%%#####****+++++#%##**++**######***+=+==++#*#%+#+**++*++#@*+-----------:::::-------=====
-----------=%%%####**+*+++#%#@####**########***+++@+++#*#%+%#*+*+#++%@*+-----------:::::--------====
-----------:%%%###****+*##*+#%%#####*########***++++++#%%%+#@*****++@@*+-------------::---------====
-----------%%%#####*#****+++@@%%######%%#####***++++++*%@@++##@+*%%*%@*=-----==-----:::---------====
----------:%%#########******@@%%%%%%%%%%%####****+++++=@@%++###*###*#@*=-----==------::---------====
----------#%%%%%####**####**@@%%%%%@@@@%####*****++++@=@@%=+****+#%*%@**+----====-----:--------=====
""".strip("\n")

_PORTRAIT_DENSITY = {char: index for index, char in enumerate(" .:-=+*#%@")}


def _pick_ascii_cell(bucket: list[str]) -> str:
    visible = [char for char in bucket if char != " "]
    if not visible:
        return " "

    counts = Counter(visible)
    return max(counts, key=lambda char: (counts[char], _PORTRAIT_DENSITY.get(char, -1)))


def render_portrait(max_width: int, max_height: int) -> str:
    """Scale the portrait so it fits the current pane without clipping."""
    lines = PORTRAIT_PLACEHOLDER.splitlines()
    source_height = len(lines)
    source_width = max(len(line) for line in lines)

    if max_width <= 0 or max_height <= 0:
        return PORTRAIT_PLACEHOLDER

    scale = max(source_width / max_width, source_height / max_height, 1)
    target_width = max(1, min(source_width, int(source_width / scale)))
    target_height = max(1, min(source_height, int(source_height / scale)))

    scaled_lines: list[str] = []
    for target_y in range(target_height):
        start_y = int(target_y * source_height / target_height)
        end_y = max(start_y + 1, int((target_y + 1) * source_height / target_height))

        row_chars: list[str] = []
        for target_x in range(target_width):
            start_x = int(target_x * source_width / target_width)
            end_x = max(start_x + 1, int((target_x + 1) * source_width / target_width))

            bucket = [
                line[x]
                for line in lines[start_y:end_y]
                for x in range(start_x, min(end_x, len(line)))
            ]
            row_chars.append(_pick_ascii_cell(bucket))

        scaled_lines.append("".join(row_chars).rstrip())

    return "\n".join(scaled_lines)

BOOT_MESSAGES = (
    "Booting MANAV.OS local profile node",
    "Loading experience timeline",
    "Mapping project graph",
    "Decrypting awards index",
    "Syncing command matrix",
    "Rendering hacker dashboard",
)

EXPERIENCE = (
    ExperienceItem(
        role="Chief Technology Officer",
        company="SAVREATS",
        location="Remote",
        period="Jan 2026 - Present",
        highlights=(
            "Architecting a dining deals platform spanning React, React Native, and Supabase.",
            "Built digital vouchers, one-tap payments, feature flags, observability, and CI/CD.",
            "Driving product strategy, UX flows, database design, and performance end-to-end.",
        ),
    ),
    ExperienceItem(
        role="Lead UI/UX Designer",
        company="UrbanNest Technologies FZE",
        location="Sharjah, UAE",
        period="Aug 2025 - Dec 2025",
        highlights=(
            "Led end-to-end UI/UX for a gadget-rental mobile app with 40+ high-fidelity screens.",
            "Built reusable Figma components and brand guidelines for scalable developer handoff.",
        ),
    ),
    ExperienceItem(
        role="Web Developer Intern",
        company="TenderCare FZE",
        location="On-Site",
        period="Jun 2025 - Aug 2025",
        highlights=(
            "Designed and developed responsive healthcare interfaces across product and landing pages.",
            "Tested and debugged Capsule 8 software and produced a comprehensive user manual.",
            "Integrated secure PHP and SMTP form handling for production user submissions.",
        ),
    ),
    ExperienceItem(
        role="Machine Learning Intern",
        company="Embrizon Technologies",
        location="Remote",
        period="May 2024 - Jul 2024",
        highlights=(
            "Built an end-to-end fake-news classification pipeline using NLP preprocessing and TF-IDF.",
            "Trained and compared Logistic Regression and Naive Bayes models for best accuracy.",
            "Worked in Python with NLTK and scikit-learn for feature engineering and evaluation.",
        ),
    ),
)

PROJECTS = (
    ProjectItem(
        name="AirInductSim",
        subtitle="Electromagnetic simulation platform",
        highlights=(
            "Interactive platform for coil modeling, simulation, and 3D visualization.",
            "Supports self/mutual inductance and Helmholtz analysis with real-time controls.",
            "Includes export tools for datasets and simulation animations.",
        ),
        tech_stack=("TypeScript", "React", "React Native", "Next.js", "Three.js", "Python", "MATLAB", "Supabase"),
    ),
    ProjectItem(
        name="ResQMe",
        subtitle="Disaster emergency response application",
        highlights=(
            "Hackathon-winning emergency response app with location-aware alerts and responder coordination.",
            "Designed AI-assisted crisis support, medical ID workflows, and tracking modules.",
            "Built cross-platform mobile flows with accessibility and offline-oriented thinking.",
        ),
        tech_stack=("React Native", "Expo", "TypeScript", "Firebase", "Firestore", "Google Maps API", "Figma"),
    ),
    ProjectItem(
        name="BITS Physical Education LMS",
        subtitle="Full-stack LMS for 500+ students",
        highlights=(
            "Built a learning management platform for physical education courses and attendance tracking.",
            "Added fitness assessments, progress analytics, course materials, and notifications.",
            "Created secure admin dashboards for monitoring student performance and engagement.",
        ),
        tech_stack=("Next.js", "TypeScript", "React", "PocketBase", "Tailwind CSS", "Chart.js"),
    ),
)

AWARDS = (
    AwardItem("1st Prize", "BITS Tech Fest '25 Hackathon", "May 2025"),
    AwardItem("3rd Prize", "Alibaba Cloud AI Hackathon UAE", "Oct 2025"),
    AwardItem("2nd Prize", "Crazy Hackathon, ACM BPDC", "Oct 2025"),
    AwardItem("Best UI/UX", "Ready Player One Hackathon, MTC", "Nov 2025"),
    AwardItem("1st Prize", "Blender Workshop, Ohcorp BPDC", "Dec 2025"),
)

LEADERSHIP = (
    LeadershipItem("IT Head", "Creative LAB, BPDC", "Feb 2026 - Present"),
    LeadershipItem("Technical Head", "E-Summit '26 BPDC", "Nov 2025 - Present"),
    LeadershipItem("Technical & Digital Creative Co-Head", "Jashn '26 - BITS Pilani Dubai", "Dec 2025 - Present"),
    LeadershipItem("Technical Co-Head", "BITS Sports Festival (BSF '25)", "Sep 2025 - Dec 2025"),
    LeadershipItem("Marketing Head", "E-Cell BPDC", "Jun 2025 - Present"),
    LeadershipItem("Web Developer", "Student Council BPDC", "Jun 2025 - Present"),
    LeadershipItem("Graphic Designer & Social Media Coordinator", "Student Council BPDC", "Jun 2025 - Present"),
    LeadershipItem("Marketing Executive", "ACM BPDC & LUG BPDC", "May 2025 - Present"),
    LeadershipItem("Media Executive", "The M.A.D Club BPDC", "May 2025 - Present"),
    LeadershipItem("Treasurer", "Expressions - Public Speaking Club BPDC", "Jun 2024 - May 2025"),
)

EDUCATION = (
    (
        "BITS Pilani, Dubai Campus",
        "B.E. Computer Science",
        "Aug 2023 - Present",
        "Dubai, UAE",
    ),
    (
        "Apeejay School, Saket",
        "CBSE Senior Secondary",
        "Class 10-12",
        "New Delhi, India",
    ),
    (
        "Amrita Vidyalayam",
        "CBSE Primary and Secondary",
        "Nursery - Class 10",
        "New Delhi, India",
    ),
)

SKILLS = {
    "Languages": ("TypeScript", "JavaScript", "Python", "SQL", "PHP", "Swift", "Java", "HTML/CSS"),
    "Frameworks": ("React", "Next.js", "React Native", "Node.js", "Three.js", "Express.js", "Tailwind CSS"),
    "Tools": ("Git", "Docker", "Supabase", "PocketBase", "Figma", "Blender", "Postman", "Xcode"),
    "AI / Data": ("scikit-learn", "TensorFlow", "PyTorch", "NLP", "TF-IDF", "Prompt Design"),
}

COMMAND_HELP = {
    "help": "Show the command list and navigation tips.",
    "about": "Open the profile overview panel.",
    "projects": "Show flagship builds and tech stacks.",
    "skills": "Inspect language, framework, and tool coverage.",
    "experience": "Load the experience timeline.",
    "resume": "Render the full resume dashboard.",
    "github": "Show GitHub handle and repository link.",
    "linkedin": "Show LinkedIn profile details.",
    "contact": "Show email, links, and location info.",
    "clear": "Clear the information panel.",
    "exit": "Quit the terminal portfolio.",
}
