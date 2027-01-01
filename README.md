# Grav Content Tools

List Markdown files in a local Grav pages tree as JSON. The command reads the
directory and prints an inventory. It does not start Grav, open a database, or
write to the site.

**License: [MIT](LICENSE).**

## Screenshot

![Grav Content Tools listing the example page, route and title as JSON](docs/screenshots/grav-content-tools.png)

Captured from the included example.

## Requirements

- Python 3.10 or newer
- PyYAML, installed with the package

## Install

From a virtual environment:

```bash
python -m pip install .
```

## Quick start

```bash
grav-content example
python -m unittest
```

The included example maps `example/01.guides/02.first-post/item.md` to
`/guides/woodland`.

## Output

Each row contains:

- `path`: the Markdown path relative to the pages directory
- `route`: a candidate public route
- `title`: the front-matter title, or an empty string
- `published`: `false` only when front matter sets `published: false`

Draft titles are included, so review the JSON before sharing it.

## Route rules

- Each folder is a page.
- Numeric folder prefixes such as `01.` are removed.
- A front-matter `slug` replaces the last route segment.
- Hidden path segments and symlink files are skipped.
- Invalid metadata stops the scan.
- Duplicate routes stay visible in the output.

Language negotiation, redirects, plugin rules, and scheduled publishing are
outside this offline approximation. Use the command on trusted project
directories.

## License

MIT. See [LICENSE](LICENSE).
