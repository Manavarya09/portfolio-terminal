from __future__ import annotations

from typing import Iterable

from pyfiglet import Figlet
from rich.align import Align
from rich.console import Group, RenderableType
from rich.rule import Rule
from rich.table import Table
from rich.text import Text

from portfolio_data import (
    AWARDS,
    COMMAND_HELP,
    EDUCATION,
    EMAIL,
    EXPERIENCE,
    GITHUB_HANDLE,
    GITHUB_URL,
    LEADERSHIP,
    LINKEDIN_HANDLE,
    LINKEDIN_URL,
    LOCATION,
    NAME,
    PORTFOLIO_URL,
    PROJECTS,
    SKILLS,
    SUBTITLE,
    SUMMARY,
)


CYAN = "#67f7ff"
MAGENTA = "#ff4fd8"
PURPLE = "#9a7cff"
GREEN = "#79ffb0"
WHITE = "#f6fbff"
DIM = "#7e8ca8"
AMBER = "#ffca70"


def _title(text: str) -> Text:
    return Text(f"[ {text.upper()} ]", style=f"bold {CYAN}")


def _meta(text: str) -> Text:
    return Text(text, style=DIM)


def _bullets(items: Iterable[str], prefix: str = "  > ") -> list[Text]:
    return [Text(f"{prefix}{item}", style=WHITE) for item in items]


def _two_column_table(rows: Iterable[tuple[str, str]]) -> Table:
    table = Table.grid(expand=True)
    table.add_column(style=f"bold {CYAN}", width=14)
    table.add_column(style=WHITE, ratio=1)
    for key, value in rows:
        table.add_row(key, value)
    return table


def build_identity_view(active_view: str, compact: bool = False) -> RenderableType:
    figlet = Figlet(font="mini" if compact else "small", width=22 if compact else 34)
    lines = ("MANAV", "ARYA", "SINGH") if not compact else ("MANAV", "SINGH")
    name_blocks = [figlet.renderText(line).rstrip() for line in lines]
    ascii_name = Text("\n".join(name_blocks), style=f"bold {MAGENTA}")

    stats = _two_column_table(
        (
            ("Mode", "Local terminal dashboard"),
            ("View", active_view.upper()),
            ("Focus", "AI systems, UX, full-stack engineering"),
            ("Scroll", "Arrow keys / PgUp / PgDn / Home / End"),
        )
    )

    shortcuts = Table(expand=True, show_header=True, header_style=f"bold {PURPLE}")
    shortcuts.add_column("Cmd", style=f"bold {GREEN}", width=12)
    shortcuts.add_column("Action", style=WHITE)
    commands = ("resume", "projects", "skills", "contact") if compact else (
        "resume",
        "experience",
        "projects",
        "skills",
        "contact",
        "help",
    )
    for command in commands:
        shortcuts.add_row(command, COMMAND_HELP[command])

    return Group(
        Align.center(ascii_name),
        Text(SUBTITLE, style=f"bold {WHITE}", justify="center"),
        Text("", justify="center"),
        stats,
        Rule(style=PURPLE),
        shortcuts,
    )


def build_help_view() -> RenderableType:
    table = Table(expand=True, show_header=True, header_style=f"bold {MAGENTA}")
    table.add_column("Command", style=f"bold {CYAN}", width=14)
    table.add_column("Description", style=WHITE)
    for command, description in COMMAND_HELP.items():
        table.add_row(command, description)

    tips = _two_column_table(
        (
            ("Type", "Start typing anywhere in the app."),
            ("Enter", "Execute the current command."),
            ("Escape", "Clear the command buffer."),
            ("Scroll", "Use arrow keys or page navigation."),
        )
    )

    return Group(
        _title("Command Matrix"),
        table,
        Rule(style=PURPLE),
        _title("Navigation"),
        tips,
    )


def build_about_view() -> RenderableType:
    profile = _two_column_table(
        (
            ("Name", NAME),
            ("Base", LOCATION),
            ("Degree", "B.E. Computer Science - BITS Pilani Dubai"),
            ("Portfolio", PORTFOLIO_URL),
        )
    )

    highlights = Table(expand=True, show_header=True, header_style=f"bold {MAGENTA}")
    highlights.add_column("Signal", style=f"bold {CYAN}", width=18)
    highlights.add_column("Details", style=WHITE)
    highlights.add_row("Core Theme", SUMMARY)
    highlights.add_row("Current Role", "CTO at SAVREATS, building a consumer dining platform.")
    highlights.add_row("Strength", "Combines product design, systems thinking, and rapid full-stack delivery.")

    return Group(
        _title("Profile Overview"),
        profile,
        Rule(style=PURPLE),
        _title("Snapshot"),
        highlights,
    )


def build_experience_view() -> RenderableType:
    blocks: list[RenderableType] = [_title("Experience Timeline")]
    for item in EXPERIENCE:
        blocks.append(Text.assemble((item.role, f"bold {MAGENTA}"), ("  @  ", DIM), (item.company, f"bold {WHITE}")))
        blocks.append(_meta(f"{item.period} | {item.location}"))
        blocks.extend(_bullets(item.highlights))
        blocks.append(Rule(style="#16213a"))
    return Group(*blocks[:-1])


def build_projects_view() -> RenderableType:
    blocks: list[RenderableType] = [_title("Flagship Projects")]
    for project in PROJECTS:
        blocks.append(Text.assemble((project.name, f"bold {MAGENTA}"), ("  /  ", DIM), (project.subtitle, f"bold {WHITE}")))
        blocks.extend(_bullets(project.highlights))
        blocks.append(Text(f"  stack: {', '.join(project.tech_stack)}", style=f"bold {GREEN}"))
        blocks.append(Rule(style="#16213a"))
    return Group(*blocks[:-1])


def build_skills_view() -> RenderableType:
    table = Table(expand=True, show_header=True, header_style=f"bold {MAGENTA}")
    table.add_column("Category", style=f"bold {CYAN}", width=16)
    table.add_column("Stack", style=WHITE)
    for category, skills in SKILLS.items():
        table.add_row(category, ", ".join(skills))
    return Group(_title("Skills Grid"), table)


def build_resume_view() -> RenderableType:
    education = Table(expand=True, show_header=True, header_style=f"bold {MAGENTA}")
    education.add_column("Institution", style=f"bold {CYAN}", width=28)
    education.add_column("Program", style=WHITE, width=24)
    education.add_column("Period", style=GREEN, width=20)
    education.add_column("Location", style=DIM)
    for school, program, period, location in EDUCATION:
        education.add_row(school, program, period, location)

    awards = Table(expand=True, show_header=True, header_style=f"bold {MAGENTA}")
    awards.add_column("Award", style=f"bold {CYAN}", width=14)
    awards.add_column("Event", style=WHITE)
    awards.add_column("Date", style=GREEN, width=12)
    for item in AWARDS:
        awards.add_row(item.title, item.event, item.date)

    leadership = Table(expand=True, show_header=True, header_style=f"bold {MAGENTA}")
    leadership.add_column("Role", style=f"bold {CYAN}", width=24)
    leadership.add_column("Organization", style=WHITE)
    leadership.add_column("Period", style=GREEN, width=20)
    for item in LEADERSHIP:
        leadership.add_row(item.role, item.organization, item.period)

    summary = _two_column_table(
        (
            ("Profile", SUMMARY),
            ("Links", f"{EMAIL} | {GITHUB_URL} | {LINKEDIN_URL}"),
            ("Focus", "AI products, full-stack apps, systems design, and polished UI/UX."),
        )
    )

    return Group(
        _title("Resume Dashboard"),
        summary,
        Rule(style=PURPLE),
        _title("Education"),
        education,
        Rule(style=PURPLE),
        build_experience_view(),
        Rule(style=PURPLE),
        build_projects_view(),
        Rule(style=PURPLE),
        _title("Leadership"),
        leadership,
        Rule(style=PURPLE),
        _title("Awards"),
        awards,
        Rule(style=PURPLE),
        build_skills_view(),
    )


def build_github_view() -> RenderableType:
    return Group(
        _title("GitHub Link"),
        _two_column_table(
            (
                ("Handle", GITHUB_HANDLE),
                ("URL", GITHUB_URL),
                ("Signal", "Production websites, event systems, mobile apps, and experiments."),
            )
        ),
    )


def build_linkedin_view() -> RenderableType:
    return Group(
        _title("LinkedIn Link"),
        _two_column_table(
            (
                ("Handle", LINKEDIN_HANDLE),
                ("URL", LINKEDIN_URL),
                ("Note", "Use this profile for the SSH landing page contact CTA."),
            )
        ),
    )


def build_contact_view() -> RenderableType:
    contacts = _two_column_table(
        (
            ("Email", EMAIL),
            ("GitHub", GITHUB_URL),
            ("LinkedIn", LINKEDIN_URL),
            ("Portfolio", PORTFOLIO_URL),
            ("Location", LOCATION),
        )
    )

    availability = Table(expand=True, show_header=True, header_style=f"bold {MAGENTA}")
    availability.add_column("Channel", style=f"bold {CYAN}", width=14)
    availability.add_column("Use", style=WHITE)
    availability.add_row("Email", "Best path for project inquiries and collaboration.")
    availability.add_row("GitHub", "Code, repositories, and technical footprint.")
    availability.add_row("LinkedIn", "Professional profile and resume-aligned background.")

    return Group(_title("Contact Matrix"), contacts, Rule(style=PURPLE), availability)


def build_clear_view() -> RenderableType:
    return Group(
        Align.center(Text("INFO PANEL CLEARED", style=f"bold {MAGENTA}")),
        Align.center(Text("Type help to reload the command matrix.", style=WHITE)),
    )


def build_unknown_command_view(command: str) -> RenderableType:
    return Group(
        _title("Unknown Command"),
        Text(f"Command not found: {command}", style=f"bold {AMBER}"),
        Text("Use help to inspect the available dashboard actions.", style=WHITE),
    )


def build_view(command: str) -> RenderableType:
    views = {
        "help": build_help_view,
        "about": build_about_view,
        "projects": build_projects_view,
        "skills": build_skills_view,
        "experience": build_experience_view,
        "resume": build_resume_view,
        "github": build_github_view,
        "linkedin": build_linkedin_view,
        "contact": build_contact_view,
        "clear": build_clear_view,
    }
    if command not in views:
        return build_unknown_command_view(command)
    return views[command]()


def build_boot_banner(lines: list[str], step: int, total_steps: int, message: str) -> RenderableType:
    visible_lines = max(1, min(len(lines), 1 + step // 2))
    banner = Text("\n".join(lines[:visible_lines]), style=f"bold {CYAN}")
    filled = int((step / total_steps) * 28)
    meter = "[" + ("#" * filled).ljust(28, ".") + "]"
    meter_text = Text.assemble(
        ("boot ", f"bold {MAGENTA}"),
        (meter, f"bold {GREEN}"),
        (f" {int((step / total_steps) * 100):>3d}%", f"bold {WHITE}"),
    )
    log = Text(message, style=WHITE, justify="center")
    tip = Text("warming startup animation, resume renderer, and command shell", style=DIM, justify="center")
    return Group(Align.center(banner), Text(""), Align.center(meter_text), Align.center(log), Align.center(tip))


def build_status_line(active_view: str, status_message: str, compact: bool = False) -> RenderableType:
    if compact:
        return Text.assemble(
            ("view ", f"bold {MAGENTA}"),
            (active_view.upper(), f"bold {CYAN}"),
            ("  |  ", DIM),
            (status_message, WHITE),
        )
    return Text.assemble(
        ("view ", f"bold {MAGENTA}"),
        (active_view.upper(), f"bold {CYAN}"),
        ("  |  ", DIM),
        ("nav ", f"bold {MAGENTA}"),
        ("UP DOWN PGUP PGDN HOME END", WHITE),
        ("  |  ", DIM),
        ("status ", f"bold {MAGENTA}"),
        (status_message, WHITE),
    )


def build_command_bar(buffer: str, cursor_visible: bool, compact: bool = False) -> RenderableType:
    prompt = Text.assemble(
        ("cmd://", f"bold {MAGENTA}"),
        (f"{NAME.split()[0].lower()}@portfolio", f"bold {CYAN}"),
        (" > ", f"bold {GREEN}"),
    )
    fallback = "help | resume | contact" if compact else "help | about | projects | skills | experience | contact"
    current = buffer if buffer else fallback
    style = WHITE if buffer else DIM
    cursor = "_" if cursor_visible else " "
    prompt.append(current, style=style)
    prompt.append(cursor, style=f"bold {GREEN}")
    return prompt
