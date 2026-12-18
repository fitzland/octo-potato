"""Keep draft pages available to teachers during preview only."""

from mkdocs.exceptions import PluginError
from mkdocs.structure.files import InclusionLevel
from mkdocs.utils.meta import get_data

_preview = False


def on_startup(*, command, dirty):
    global _preview
    # MkDocs uses the build command for both build and serve --clean.
    _preview = command == "serve"


def _visible_nav(items, drafts):
    """Remove draft links and any sections left empty."""
    visible = []
    for item in items:
        if isinstance(item, str):
            if item not in drafts:
                visible.append(item)
            continue
        for title, target in item.items():
            if isinstance(target, list):
                target = _visible_nav(target, drafts)
                if target:
                    visible.append({title: target})
            elif target not in drafts:
                visible.append({title: target})
    return visible


def on_files(files, *, config):
    drafts = set()
    for file in files:
        if not file.is_documentation_page() or file.generated_by:
            continue
        if file.inclusion == InclusionLevel.DRAFT:
            drafts.add(file.src_uri)
            continue
        if not file.inclusion.is_included():
            continue

        source = file.content_string
        if not source.startswith("---"):
            continue  # Material can create an empty blog index.
        _, meta = get_data(source)
        if meta.get("status") not in ("published", "draft"):
            raise PluginError(f"{file.src_uri}: check YAML front matter and status")
        if meta["status"] == "draft":
            file.inclusion = InclusionLevel.DRAFT
            drafts.add(file.src_uri)

    if not _preview and config.nav:
        config.nav = _visible_nav(config.nav, drafts)
    return files
