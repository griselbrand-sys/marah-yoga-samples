#!/usr/bin/env python3
"""Build complete Serene and Copper Teal copies of the canonical website samples."""

from __future__ import annotations

from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
import os
import re
import sys
import tempfile
from urllib.parse import unquote, urlsplit


REPOSITORY_ROOT = Path(__file__).resolve().parent.parent
SOURCE_HUB = REPOSITORY_ROOT / "index.html"
SOURCE_STARTER = REPOSITORY_ROOT / "starter" / "index.html"
SOURCE_STANDARD_DIRECTORY = REPOSITORY_ROOT / "standard"
SHARED_STYLESHEET = REPOSITORY_ROOT / "assets" / "css" / "colorways.css"
SHARED_JAVASCRIPT = REPOSITORY_ROOT / "assets" / "js" / "main.js"


@dataclass(frozen=True)
class Theme:
    directory: str
    display_name: str
    palette: str
    theme_color: str
    favicon: str


THEMES = (
    Theme(
        directory="serene",
        display_name="Serene",
        palette="serenity",
        theme_color="#F1F7F7",
        favicon="favicon-serenity.svg",
    ),
    Theme(
        directory="copper-teal",
        display_name="Copper Teal",
        palette="copper-teal",
        theme_color="#F5EEE4",
        favicon="favicon-copper-teal.svg",
    ),
)

ATTRIBUTE_PATTERN = re.compile(
    r"(?P<name>\b(?:href|src|content))(?P<space>\s*=\s*)"
    r"(?P<quote>[\"'])(?P<value>.*?)(?P=quote)",
    re.IGNORECASE,
)
TAG_PATTERN = re.compile(r"<[^!][^>]*>", re.DOTALL)
STYLESHEET_PATTERN = re.compile(
    r"<link\b"
    r"(?=[^>]*\brel\s*=\s*[\"']stylesheet[\"'])"
    r"(?=[^>]*\bhref\s*=\s*[\"'][^\"']*style\.css[\"'])[^>]*>",
    re.IGNORECASE,
)
COLORWAYS_LINK_PATTERN = re.compile(
    r"[ \t]*<link\b(?=[^>]*\bhref\s*=\s*[\"'][^\"']*colorways\.css[\"'])"
    r"[^>]*>[ \t]*(?:\r?\n)?",
    re.IGNORECASE,
)
NAV_PATTERN = re.compile(r"<nav\b[^>]*>.*?</nav>", re.IGNORECASE | re.DOTALL)
THEME_COLOR_PATTERN = re.compile(
    r"<meta\b(?=[^>]*\bname\s*=\s*[\"']theme-color[\"'])[^>]*>",
    re.IGNORECASE,
)
VIEWPORT_PATTERN = re.compile(
    r"<meta\b(?=[^>]*\bname\s*=\s*[\"']viewport[\"'])[^>]*>",
    re.IGNORECASE,
)
ICON_LINK_PATTERN = re.compile(
    r"<link\b(?=[^>]*\brel\s*=\s*[\"']icon[\"'])[^>]*>",
    re.IGNORECASE,
)


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.references: list[tuple[str, str]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        del tag
        attributes = {name.lower(): value for name, value in attrs if value is not None}
        for name in ("href", "src"):
            if name in attributes:
                self.references.append((name, attributes[name]))
        content = attributes.get("content", "").strip()
        if content and (
            content.startswith((".", "assets/"))
            or content.startswith("../assets/")
        ):
            self.references.append(("content", content))

    def handle_startendtag(
        self, tag: str, attrs: list[tuple[str, str | None]]
    ) -> None:
        self.handle_starttag(tag, attrs)


def read_source(path: Path) -> str:
    if not path.is_file():
        raise RuntimeError(f"Required source is missing: {relative(path)}")
    return path.read_text(encoding="utf-8")


def relative(path: Path) -> str:
    try:
        return path.relative_to(REPOSITORY_ROOT).as_posix()
    except ValueError:
        return path.as_posix()


def require_marker(text: str, marker: str, source: Path, description: str) -> None:
    if marker not in text:
        raise RuntimeError(
            f"{relative(source)} does not contain the expected {description}: {marker!r}"
        )


def source_documents() -> tuple[str, list[tuple[Path, str]]]:
    hub = read_source(SOURCE_HUB)
    plans = [(SOURCE_STARTER, read_source(SOURCE_STARTER))]

    if not SOURCE_STANDARD_DIRECTORY.is_dir():
        raise RuntimeError(
            f"Required source directory is missing: {relative(SOURCE_STANDARD_DIRECTORY)}"
        )
    standard_pages = sorted(SOURCE_STANDARD_DIRECTORY.glob("*.html"))
    if not standard_pages:
        raise RuntimeError(
            f"No Standard HTML pages found in {relative(SOURCE_STANDARD_DIRECTORY)}"
        )
    plans.extend((path, read_source(path)) for path in standard_pages)

    for path, text in [(SOURCE_HUB, hub), *plans]:
        require_marker(text.lstrip(), "<!doctype html>", path, "doctype")
        require_marker(text, "</html>", path, "closing html tag")

    require_marker(hub, 'aria-label="Color samples"', SOURCE_HUB, "color sample navigation")
    require_marker(hub, 'aria-label="Website plans"', SOURCE_HUB, "website plan navigation")
    require_marker(
        hub,
        'href="assets/css/style.css"',
        SOURCE_HUB,
        "canonical stylesheet link",
    )
    for path, text in plans:
        require_marker(text, 'href="../assets/css/style.css"', path, "plan stylesheet link")
        require_marker(text, 'class="sample-bar"', path, "sample disclosure bar")
    for path, text in plans:
        is_homepage = path == SOURCE_STARTER or path == SOURCE_STANDARD_DIRECTORY / "index.html"
        if not is_homepage:
            continue
        require_marker(
            text,
            "Find your calm. <em>Feel your flow.</em>",
            path,
            "approved headline",
        )

    return hub, plans


def replace_attribute(tag: str, attribute: str, value: str) -> str:
    pattern = re.compile(
        rf"(?P<name>\b{re.escape(attribute)})(?P<space>\s*=\s*)"
        rf"(?P<quote>[\"']).*?(?P=quote)",
        re.IGNORECASE,
    )
    replacement = f'{attribute}="{value}"'
    if pattern.search(tag):
        return pattern.sub(replacement, tag, count=1)

    closing = ">" if tag.endswith(">") else ""
    body = tag[:-1] if closing else tag
    return f'{body.rstrip()} {replacement}{closing}'


def get_attribute(tag: str, attribute: str) -> str:
    match = re.search(
        rf"\b{re.escape(attribute)}\s*=\s*([\"'])(.*?)\1",
        tag,
        re.IGNORECASE | re.DOTALL,
    )
    return match.group(2) if match else ""


def set_palette(text: str, palette: str) -> str:
    match = re.search(r"<html\b[^>]*>", text, re.IGNORECASE)
    if not match:
        raise RuntimeError("Could not find the root <html> element")
    replacement = replace_attribute(match.group(0), "data-palette", palette)
    return text[: match.start()] + replacement + text[match.end() :]


def set_theme_color(text: str, color: str) -> str:
    match = THEME_COLOR_PATTERN.search(text)
    if match:
        replacement = replace_attribute(match.group(0), "content", color)
        return text[: match.start()] + replacement + text[match.end() :]

    viewport = VIEWPORT_PATTERN.search(text)
    if not viewport:
        raise RuntimeError("Could not find the viewport meta element")
    addition = f'\n<meta name="theme-color" content="{color}">'
    return text[: viewport.end()] + addition + text[viewport.end() :]


def rewrite_asset_paths(text: str, generated_level: str) -> str:
    def rewrite_tag(match: re.Match[str]) -> str:
        tag = match.group(0)

        def rewrite_attribute(attribute_match: re.Match[str]) -> str:
            value = attribute_match.group("value")
            rewritten = value
            if value.startswith("assets/"):
                rewritten = (
                    f"../{value}"
                    if generated_level == "hub"
                    else f"../../{value}"
                )
            elif value.startswith("../assets/") and generated_level == "plan":
                rewritten = f"../{value}"
            return (
                f"{attribute_match.group('name')}"
                f"{attribute_match.group('space')}"
                f"{attribute_match.group('quote')}"
                f"{rewritten}"
                f"{attribute_match.group('quote')}"
            )

        return ATTRIBUTE_PATTERN.sub(rewrite_attribute, tag)

    return TAG_PATTERN.sub(rewrite_tag, text)


def set_theme_favicon(text: str, favicon: str) -> str:
    matches = list(ICON_LINK_PATTERN.finditer(text))
    if len(matches) != 1:
        raise RuntimeError(f"Expected one icon link, found {len(matches)}")
    match = matches[0]
    tag = match.group(0)
    href = get_attribute(tag, "href")
    if not href.endswith("/favicon.svg"):
        raise RuntimeError(f"Unexpected favicon path: {href}")
    rewritten = tag.replace(href, href[: -len("favicon.svg")] + favicon)
    return text[: match.start()] + rewritten + text[match.end() :]


def add_colorways_stylesheet(text: str, generated_level: str) -> str:
    text = COLORWAYS_LINK_PATTERN.sub("", text)
    matches = list(STYLESHEET_PATTERN.finditer(text))
    if len(matches) != 1:
        raise RuntimeError(
            f"Expected one existing style.css link, found {len(matches)}"
        )
    match = matches[0]
    stylesheet_path = (
        "../assets/css/colorways.css"
        if generated_level == "hub"
        else "../../assets/css/colorways.css"
    )
    addition = (
        match.group(0)
        + f'\n<link rel="stylesheet" href="{stylesheet_path}">'
    )
    return text[: match.start()] + addition + text[match.end() :]


def append_theme_to_sample_bar(text: str, display_name: str) -> str:
    bar = re.search(
        r"<div\b[^>]*\bclass\s*=\s*[\"'][^\"']*\bsample-bar\b[^\"']*[\"'][^>]*>",
        text,
        re.IGNORECASE,
    )
    if not bar:
        raise RuntimeError("Could not find the sample-bar element")

    strong = re.search(r"<strong>(.*?)</strong>", text[bar.end() :], re.DOTALL)
    if not strong:
        raise RuntimeError("Could not find the sample-bar strong element")
    start = bar.end() + strong.start(1)
    end = bar.end() + strong.end(1)
    current = text[start:end]
    if display_name not in current:
        text = text[:end] + f" \u00b7 {display_name}" + text[end:]
    return text


def rewrite_hub_theme_navigation(text: str, theme: Theme) -> str:
    theme_targets = {
        "./": "../",
        "./index.html": "../",
        "serene/": "../serene/",
        "serene/index.html": "../serene/",
        "copper-teal/": "../copper-teal/",
        "copper-teal/index.html": "../copper-teal/",
    }
    current_target = f"../{theme.directory}/"
    found = False

    def rewrite_nav(nav_match: re.Match[str]) -> str:
        nonlocal found
        nav = nav_match.group(0)
        if get_attribute(nav[: nav.find(">") + 1], "aria-label") != "Color samples":
            return nav
        found = True

        def rewrite_anchor(anchor_match: re.Match[str]) -> str:
            anchor = anchor_match.group(0)
            href = get_attribute(anchor, "href")
            if href not in theme_targets:
                return anchor
            target = theme_targets[href]
            anchor = re.sub(
                r"\s+aria-current\s*=\s*(?:[\"'][^\"']*[\"']|[^\s>]+)",
                "",
                anchor,
                count=1,
                flags=re.IGNORECASE,
            )
            anchor = re.sub(
                rf"(\bhref\s*=\s*)([\"']){re.escape(href)}\2",
                lambda match: (
                    f"{match.group(1)}{match.group(2)}"
                    f"{target}{match.group(2)}"
                ),
                anchor,
                count=1,
                flags=re.IGNORECASE,
            )
            if target == current_target:
                anchor = replace_attribute(anchor, "aria-current", "page")
            return anchor

        return re.sub(r"<a\b[^>]*>", rewrite_anchor, nav, flags=re.IGNORECASE)

    text = NAV_PATTERN.sub(rewrite_nav, text)
    if not found:
        raise RuntimeError('Could not find the nav aria-label="Color samples"')
    return text


def rewrite_hub_design_link(text: str) -> str:
    updated, count = re.subn(
        r"(\bhref\s*=\s*)([\"'])design/\2",
        r"\1\2../design/\2",
        text,
        count=1,
        flags=re.IGNORECASE,
    )
    if count != 1:
        raise RuntimeError("Could not find the canonical design/ link")
    return updated


def render_hub(source: str, theme: Theme) -> str:
    text = set_palette(source, theme.palette)
    text = set_theme_color(text, theme.theme_color)
    text = rewrite_asset_paths(text, "hub")
    text = set_theme_favicon(text, theme.favicon)
    text = add_colorways_stylesheet(text, "hub")
    text = rewrite_hub_theme_navigation(text, theme)
    text = rewrite_hub_design_link(text)
    return text


def render_plan(source: str, theme: Theme) -> str:
    text = set_palette(source, theme.palette)
    text = set_theme_color(text, theme.theme_color)
    text = rewrite_asset_paths(text, "plan")
    text = set_theme_favicon(text, theme.favicon)
    text = add_colorways_stylesheet(text, "plan")
    text = append_theme_to_sample_bar(text, theme.display_name)
    return text


def collect_documents(
    hub_source: str, plan_sources: list[tuple[Path, str]]
) -> dict[Path, tuple[Theme, str]]:
    documents: dict[Path, tuple[Theme, str]] = {}
    for theme in THEMES:
        hub_path = REPOSITORY_ROOT / theme.directory / "index.html"
        documents[hub_path] = (theme, render_hub(hub_source, theme))

        starter_path = (
            REPOSITORY_ROOT / theme.directory / "starter" / "index.html"
        )
        documents[starter_path] = (theme, render_plan(plan_sources[0][1], theme))

        for source_path, source in plan_sources[1:]:
            destination = (
                REPOSITORY_ROOT
                / theme.directory
                / "standard"
                / source_path.name
            )
            documents[destination] = (theme, render_plan(source, theme))
    return documents


def validate_document_shape(
    path: Path, theme: Theme, text: str, is_hub: bool
) -> None:
    expected_palette = f'data-palette="{theme.palette}"'
    expected_theme_color = (
        f'<meta name="theme-color" content="{theme.theme_color}">'
    )
    require_marker(text, expected_palette, path, "palette attribute")
    require_marker(text, expected_theme_color, path, "theme-color")
    require_marker(text, theme.favicon, path, "theme favicon")
    require_marker(text, "assets/css/colorways.css", path, "colorways stylesheet")
    if is_hub:
        require_marker(text, "Two plans, <em>one look.</em>", path, "hub headline")
    elif path.name == "index.html":
        require_marker(
            text,
            "Find your calm. <em>Feel your flow.</em>",
            path,
            "approved homepage headline",
        )

    if is_hub:
        require_marker(
            text,
            f'<a href="../{theme.directory}/" aria-current="page">',
            path,
            "selected theme aria-current",
        )
        require_marker(text, 'href="../design/"', path, "design link")
        unexpected = re.search(
            r"(?:\bhref|\bsrc|\bcontent)\s*=\s*([\"'])assets/",
            text,
            re.IGNORECASE,
        )
        if unexpected:
            raise RuntimeError(
                f"{relative(path)} still contains an unshifted hub asset path"
            )
    else:
        require_marker(
            text,
            f"Sample site \u00b7 ",
            path,
            "sample disclosure label",
        )
        strong = re.search(
            r'<div\b[^>]*class="sample-bar"[^>]*>.*?<strong>(.*?)</strong>',
            text,
            re.IGNORECASE | re.DOTALL,
        )
        if not strong or theme.display_name not in strong.group(1):
            raise RuntimeError(
                f"{relative(path)} is missing {theme.display_name} in the sample disclosure"
            )
        unexpected = re.search(
            r"(?:\bhref|\bsrc|\bcontent)\s*=\s*([\"'])\.\./assets/",
            text,
            re.IGNORECASE,
        )
        if unexpected:
            raise RuntimeError(
                f"{relative(path)} still contains an unshifted plan asset path"
            )


def validate_local_links(
    documents: dict[Path, tuple[Theme, str]],
    planned_directories: set[Path] | None,
) -> None:
    violations: list[str] = []
    for path, (_, text) in documents.items():
        parser = LinkCollector()
        parser.feed(text)
        parser.close()
        for attribute, value in parser.references:
            value = value.strip()
            if not value or value.startswith("#"):
                continue
            parsed = urlsplit(value)
            if parsed.scheme or parsed.netloc:
                continue
            if not parsed.path:
                continue

            candidate = (path.parent / unquote(parsed.path)).resolve()
            if (
                candidate.exists()
                or candidate in (planned_directories or set())
            ):
                continue
            violations.append(
                f"{relative(path)}: {attribute}={value!r} -> "
                f"{relative(candidate)}"
            )

    if violations:
        raise RuntimeError(
            "Generated documents contain missing local targets:\n"
            + "\n".join(violations)
        )


def planned_directory_set(documents: dict[Path, tuple[Theme, str]]) -> set[Path]:
    directories: set[Path] = set()
    for document in documents:
        parent = document.parent.resolve()
        while parent != REPOSITORY_ROOT.resolve():
            directories.add(parent)
            parent = parent.parent
    return directories


def write_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as temporary:
            temporary.write(text)
            temporary.flush()
            os.fsync(temporary.fileno())
            temporary_path = Path(temporary.name)
        temporary_path.replace(path)
    finally:
        if temporary_path and temporary_path.exists():
            temporary_path.unlink()


def verify_shared_assets() -> None:
    shared_favicons = {
        REPOSITORY_ROOT / "assets" / "img" / theme.favicon
        for theme in THEMES
    }
    required = {
        SHARED_STYLESHEET,
        SHARED_JAVASCRIPT,
        *shared_favicons,
    }
    missing = sorted(relative(path) for path in required if not path.is_file())
    if missing:
        raise RuntimeError(
            "Required shared assets are missing:\n" + "\n".join(missing)
        )
    still_referenced = [
        relative(path)
        for path in (
            REPOSITORY_ROOT / "assets" / "img" / "favicon.svg",
            REPOSITORY_ROOT
            / "assets"
            / "img"
            / "favicon-serenity.svg",
            REPOSITORY_ROOT
            / "assets"
            / "img"
            / "favicon-copper-teal.svg",
        )
        if not path.is_file()
    ]
    if still_referenced:
        raise RuntimeError(
            "Required icon files are missing:\n" + "\n".join(still_referenced)
        )


def build() -> list[Path]:
    verify_shared_assets()
    hub_source, plan_sources = source_documents()
    documents = collect_documents(hub_source, plan_sources)

    expected = {path.resolve() for path in documents}
    planned_targets = planned_directory_set(documents) | expected
    for path, (theme, text) in documents.items():
        validate_document_shape(
            path,
            theme,
            text,
            is_hub=path == REPOSITORY_ROOT / theme.directory / "index.html",
        )
    validate_local_links(documents, planned_targets)

    for path, (_, text) in documents.items():
        write_atomic(path, text)

    validate_local_links(
        {
            path: (theme, path.read_text(encoding="utf-8"))
            for path, (theme, _) in documents.items()
        },
        None,
    )

    for path, (theme, _) in documents.items():
        validate_document_shape(
            path,
            theme,
            path.read_text(encoding="utf-8"),
            is_hub=path == REPOSITORY_ROOT / theme.directory / "index.html",
        )

    return sorted(documents)


def main() -> int:
    try:
        generated = build()
    except (OSError, RuntimeError) as error:
        print(f"build-color-samples: {error}", file=sys.stderr)
        return 1

    print(f"Generated {len(generated)} documents and validated local links.")
    for path in generated:
        print(f"  {relative(path)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
