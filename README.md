# fitzhugh.us

This MkDocs Material site collects adult Bible studies, book notes and technical guides. Edit pages in `docs/` and the site menu in `mkdocs.yml`.

## Local preview

From the repository root, create a Python environment and install the pinned dependencies.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
mkdocs serve
```

Open [the local site](http://127.0.0.1:8000/). Use `mkdocs serve --clean` to preview the production menu and pages. Social card generation needs Cairo and may download fonts on the first build.

## Prepare a lesson

Follow [the lesson workflow](task-bible-study-format.md#lesson-files). Start with [lesson preparation](task-bible-study-start.md), then [review the draft](task-bible-study-revise.md) and [walk through the lesson](task-bible-study-walkthrough.md).

- Keep the same filename stem for the draft, notes and outline.
- Add the notes to the appropriate series in `mkdocs.yml`. Leave `status: draft` until the notes are ready for readers.
- To publish approved notes, set `status: published` in their front matter. The presentation date does not determine publication.

MkDocs keeps `*-draft.md` and `*-outline.md` out of production. The [publication hook](hooks/publication.py) also excludes pages marked `status: draft` and removes their menu links in production. Local previews include these pages. Anyone with access to the Git repository can still read committed drafts.

## Check and publish

```bash
mkdocs build --strict
git status --short
git diff
```

Review the generated site in `site/`. Check the menu, tags and search for the expected lessons. The build directory is ignored by Git.

Use `./up.sh` on a branch that already exists on `origin`. It pulls with fast-forward only, lists pending changes, asks for a message if needed, commits **all** changes and pushes the current branch. For a selective commit, use Git directly. If a push fails, resolve the error and rerun the script to retry the existing commit.

The site build command is `mkdocs build --strict` and the output directory is `site/`. Deploy only that directory.
