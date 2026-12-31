import logging
import os
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

import yaml
from mkdocs.exceptions import PluginError
from mkdocs.structure.files import File, InclusionLevel

logger = logging.getLogger('mkdocs.mkdocs_hooks.transform')


SECTION_INDEXES = ("bigtreetech/index.md", "biqu/index.md", "page_move.md")


def _product_nav(items, links, aliases):
    """Only change local products that have migrated in this language."""
    for item in items:
        key, value = next(iter(item.items())) if isinstance(item, dict) else (None, item)
        if isinstance(value, list):
            children = list(_product_nav(value, links, aliases))
            if children:
                yield {key: children}
        elif value in links:
            yield links[value]
        elif value not in aliases:
            yield item


class _SectionIds(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        self.ids.update(value for key, value in attrs if key == "id")


def _check_targets(lang, target, anchors):
    """Optionally check the actual pages and section IDs against a local NEO build."""
    build = os.environ.get("NEO_BUILD_DIR")
    base = f"https://neo.bttwiki.com/{lang}/docs/"
    for ref in ["", *anchors.values()]:
        url = urljoin(target, ref)
        if not url.startswith(base) or "\\" in url:
            raise PluginError(f"Expected a {lang} NEO documentation URL: {url}")
        if not build:
            continue
        parts = urlsplit(url)
        page = Path(build) / unquote(parts.path.lstrip("/")) / "index.html"
        if not page.is_file():
            raise PluginError(f"Missing NEO page: {url}")
        if parts.fragment:
            parser = _SectionIds()
            parser.feed(page.read_text(encoding="utf-8"))
            parser.close()
            if unquote(parts.fragment) not in parser.ids:
                raise PluginError(f"Missing NEO section: {url}")


def _add_redirect(files, config, source, lang, title, target, anchors, hidden):
    existing = files.get_file_from_path(source)
    if existing is not None:
        # The English build sees all source languages. Translated builds can
        # have stale copies under work/ after a migration.
        if config.theme["language"] == "en":
            raise PluginError(f"NEO redirect would overwrite an existing page: {source}")
        files.remove(existing)

    metadata = {"neo_target": target, "neo_anchors": anchors}
    if hidden:
        metadata["search"] = {"exclude": True}
    labels = config.extra["neo_redirect_labels"]
    link = labels.get(lang, labels["en"])
    content = (
        f"---\n{yaml.safe_dump(metadata)}---\n\n"
        f"# {title}\n\n[{link}]({target})\n"
    )
    files.append(File.generated(
        config, source, content=content, inclusion=InclusionLevel.NOT_IN_NAV
    ))


def generate_pages(files, config):
    language = config.theme["language"]
    # Use the localized navigation title for each generated section index.
    for section in config.nav:
        if not isinstance(section, dict):
            continue
        title, children = next(iter(section.items()))
        if not isinstance(children, list) or not children or children[0] not in SECTION_INDEXES:
            continue
        source = children[0]
        content = f"---\ntitle: {title}\ntemplate: section.html\nsearch:\n  exclude: true\n---\n"
        files.append(File.generated(config, source, content=content))

    # The English build also published Chinese sources under this old prefix.
    variants = [(language, "")]
    if language == "en":
        variants.append(("zh", "locales/zh_Hans/"))

    links = {}
    aliases = set()
    targets = set()
    for source, product in config.extra["neo_redirects"].items():
        old_names = product.get("aliases", [])
        for lang, prefix in variants:
            if "languages" in product and lang not in product["languages"]:
                continue
            title = product["title"]
            if isinstance(title, dict):
                title = title.get(lang, title["en"])
            title += " ↗"
            target = f"https://neo.bttwiki.com/{lang}/docs/{product['path']}"
            anchors = product.get("anchors", {}).get(lang, {})
            # The empty fragment selects the tutorial section for direct links and navigation.
            target = urljoin(target, anchors.get("", ""))
            if target in targets:
                raise PluginError(f"Duplicate NEO target, use aliases instead: {target}")
            targets.add(target)
            if not prefix:
                links[source] = {title: target}
                aliases.update(old_names)
            for name in [source, *old_names]:
                # A merged guide can have different section IDs at each old URL.
                sections = anchors
                if isinstance(old_names, dict) and name in old_names:
                    sections = old_names[name].get(lang, {})
                _check_targets(lang, target, sections)
                _add_redirect(
                    files, config, prefix + name, lang, title, target, sections,
                    hidden=bool(prefix) or name != source
                )

    config.nav = list(_product_nav(config.nav, links, aliases))
    return files


def skip_section_indexes(nav, config, files):
    """Keep the previous/next sequence of product pages unchanged."""
    for source in SECTION_INDEXES:
        page = files.get_file_from_path(source).page
        if page.previous_page:
            page.previous_page.next_page = page.next_page
        if page.next_page:
            page.next_page.previous_page = page.previous_page
        page.previous_page = page.next_page = None
    return nav


def transform(markdown: str, page, config, files):
    """Adapt GitHub links, line breaks and list indentation for MkDocs."""
    # Keep historical URLs available without indexing the navigation glossary or title-only pages.
    if (
        page.file.src_uri.startswith("locales/")
        or page.file.src_uri == "Navigation.md"
        or re.fullmatch(r"# [^\r\n]+", markdown.strip())
    ):
        page.meta.setdefault("search", {})["exclude"] = True

    in_code_block = 0
    in_list = False
    lines = markdown.splitlines()
    for i in range(len(lines)):
        line_out = lines[i]
        in_code_block = (in_code_block +
            len(re.findall("\s*[`]{3,}", line_out))) % 2
        if not in_code_block:
            line_out = line_out.replace('](../',
                                        f"]({config['repo_url']}blob/master/")
            line_out = re.sub("\\\s*$", "<br>", line_out)
            # check that lists at level 0 are not indented
            # (no space before *|-|1.)
            if re.match(r"^[^-*0-9 ]", line_out):
                in_list = False
            elif re.match(r"^(\*|-|\d+\.) ", line_out):
                in_list = True
            if not in_list:
                line_out = re.sub(r"^\s+(\*|-|\d+\.) ", r"\1 ", line_out)
            if line_out != lines[i]:
                logger.debug((f'[mkdocs_hooks] rewrite line {i+1}: '
                        f'"{lines[i]}" -> "{line_out}"'))
            lines[i] = line_out
    output = "\n".join(lines)
    return output
