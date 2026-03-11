from __future__ import annotations

from pyfiglet import Figlet
from rich.text import Text
from textual import events
from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, ScrollableContainer, Vertical, VerticalScroll
from textual.reactive import reactive
from textual.widgets import Static

from portfolio_data import BOOT_MESSAGES, render_portrait
from portfolio_views import (
    build_boot_banner,
    build_command_bar,
    build_identity_view,
    build_status_line,
    build_view,
)


class TerminalPortfolioApp(App[None]):
    CSS_PATH = "portfolio.tcss"
    TITLE = "Manav Arya Singh // Terminal Portfolio"
    SUB_TITLE = "Cyberpunk terminal dashboard"

    cursor_visible = reactive(True)

    def __init__(self) -> None:
        super().__init__()
        self.command_buffer = ""
        self.active_view = "resume"
        self.status_message = "dashboard ready"
        self.boot_step = 0
        self.boot_total = 34
        self.boot_messages = BOOT_MESSAGES
        self.boot_banner_lines = Figlet(font="small", width=64).renderText("MANAV.OS").rstrip().splitlines()
        self.boot_finished = False
        self._boot_timer = None

    def compose(self) -> ComposeResult:
        with Container(id="boot-overlay"):
            with Container(id="boot-panel"):
                yield Static(id="boot-content")

        with Vertical(id="app-shell"):
            with Horizontal(id="dashboard"):
                with Container(id="left-pane", classes="pane"):
                    with ScrollableContainer(id="portrait-scroll"):
                        yield Static(id="portrait-block")

                with Container(id="center-pane", classes="pane"):
                    yield Static(id="identity-block")

                with Container(id="right-pane", classes="pane"):
                    with VerticalScroll(id="content-scroll"):
                        yield Static(id="content-view")

            with Vertical(id="command-dock"):
                yield Static(id="status-line")
                yield Static(id="command-bar")

    def on_mount(self) -> None:
        self.query_one("#app-shell", Vertical).display = False
        self.query_one("#left-pane", Container).border_title = " ASCII PORTRAIT "
        self.query_one("#center-pane", Container).border_title = " IDENTITY CORE "
        self.query_one("#right-pane", Container).border_title = " INFO // RESUME "
        self._boot_timer = self.set_interval(0.11, self.advance_boot)
        self.set_interval(0.52, self.toggle_cursor)
        self.refresh_identity()
        self.refresh_prompt()
        self.update_content("resume")

    def advance_boot(self) -> None:
        if self.boot_finished:
            return

        self.boot_step += 1
        message_index = min(len(self.boot_messages) - 1, self.boot_step // 6)
        boot_content = build_boot_banner(
            self.boot_banner_lines,
            self.boot_step,
            self.boot_total,
            self.boot_messages[message_index],
        )
        self.query_one("#boot-content", Static).update(boot_content)

        if self.boot_step >= self.boot_total:
            self.finish_boot()

    def finish_boot(self) -> None:
        if self.boot_finished:
            return

        self.boot_finished = True
        if self._boot_timer is not None:
            self._boot_timer.stop()
        self.query_one("#boot-overlay", Container).display = False
        self.query_one("#app-shell", Vertical).display = True
        self.status_message = "access granted"
        self.call_after_refresh(self.refresh_portrait)
        self.refresh_status()
        self.refresh_prompt()

    def toggle_cursor(self) -> None:
        self.cursor_visible = not self.cursor_visible
        self.refresh_prompt()

    def watch_cursor_visible(self) -> None:
        self.refresh_prompt()

    def refresh_prompt(self) -> None:
        compact = self.size.width < 110
        self.query_one("#command-bar", Static).update(build_command_bar(self.command_buffer, self.cursor_visible, compact))

    def refresh_status(self) -> None:
        compact = self.size.width < 110
        self.query_one("#status-line", Static).update(build_status_line(self.active_view, self.status_message, compact))

    def refresh_identity(self) -> None:
        compact = self.size.width < 110
        self.query_one("#identity-block", Static).update(build_identity_view(self.active_view, compact))

    def refresh_portrait(self) -> None:
        portrait_scroll = self.query_one("#portrait-scroll", ScrollableContainer)
        portrait_widget = self.query_one("#portrait-block", Static)

        if portrait_scroll.size.width <= 0 or portrait_scroll.size.height <= 0:
            return

        portrait = render_portrait(
            max_width=max(1, portrait_scroll.size.width),
            max_height=max(1, portrait_scroll.size.height),
        )
        portrait_widget.update(Text(portrait, no_wrap=True))

    def update_content(self, command: str) -> None:
        self.query_one("#content-view", Static).update(build_view(command))
        compact = self.size.width < 110
        self.query_one("#right-pane", Container).border_title = f" {command.upper()} " if compact else f" INFO // {command.upper()} "
        self.query_one("#content-scroll", VerticalScroll).scroll_home(animate=False)
        self.active_view = command
        self.refresh_identity()
        self.refresh_status()

    def process_command(self, raw_command: str) -> None:
        command = raw_command.strip().lower()
        if not command:
            self.status_message = "buffer empty"
            self.refresh_status()
            return

        if command == "exit":
            self.exit()
            return

        known_commands = {
            "help",
            "about",
            "projects",
            "skills",
            "experience",
            "resume",
            "github",
            "linkedin",
            "contact",
            "clear",
        }

        if command not in known_commands:
            self.status_message = f"unknown command: {command}"
            self.query_one("#content-view", Static).update(build_view(command))
            self.query_one("#content-scroll", VerticalScroll).scroll_home(animate=False)
            compact = self.size.width < 110
            self.query_one("#right-pane", Container).border_title = " ERROR " if compact else " INFO // ERROR "
            self.refresh_status()
            return

        self.status_message = f"loaded {command}"
        self.update_content(command)

    def action_scroll_up(self) -> None:
        self.query_one("#content-scroll", VerticalScroll).scroll_relative(y=-3, animate=False)

    def action_scroll_down(self) -> None:
        self.query_one("#content-scroll", VerticalScroll).scroll_relative(y=3, animate=False)

    def action_page_up(self) -> None:
        self.query_one("#content-scroll", VerticalScroll).scroll_page_up(animate=False)

    def action_page_down(self) -> None:
        self.query_one("#content-scroll", VerticalScroll).scroll_page_down(animate=False)

    def action_scroll_top(self) -> None:
        self.query_one("#content-scroll", VerticalScroll).scroll_home(animate=False)

    def action_scroll_bottom(self) -> None:
        self.query_one("#content-scroll", VerticalScroll).scroll_end(animate=False)

    def on_key(self, event: events.Key) -> None:
        if not self.boot_finished:
            return

        if event.key == "enter":
            self.process_command(self.command_buffer)
            self.command_buffer = ""
            self.refresh_prompt()
            return

        if event.key == "backspace":
            self.command_buffer = self.command_buffer[:-1]
            self.refresh_prompt()
            return

        if event.key == "escape":
            self.command_buffer = ""
            self.status_message = "command buffer cleared"
            self.refresh_prompt()
            self.refresh_status()
            return

        if event.key == "up":
            self.action_scroll_up()
            return

        if event.key == "down":
            self.action_scroll_down()
            return

        if event.key == "pageup":
            self.action_page_up()
            return

        if event.key == "pagedown":
            self.action_page_down()
            return

        if event.key == "home":
            self.action_scroll_top()
            return

        if event.key == "end":
            self.action_scroll_bottom()
            return

        if event.character and event.character.isprintable():
            self.command_buffer += event.character
            self.refresh_prompt()

    def on_resize(self, _: events.Resize) -> None:
        if not self.is_mounted:
            return
        if self.boot_finished:
            self.call_after_refresh(self.refresh_portrait)
            self.refresh_identity()
            self.refresh_status()
            self.refresh_prompt()


if __name__ == "__main__":
    TerminalPortfolioApp().run()
