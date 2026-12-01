# tech-stack-rules

An open dataset about software technologies, as YAML: how a technology is
recognised in a code base, what it is, which category and ecosystem it belongs
to, and the names and CPEs of delivered binaries. Technology scanners, SBOM
generators and inventory tools can use it to detect and name the technologies a
project uses.

| Folder | Content |
|---|---|
| `techs/<category>/<tech>.yaml` | technology rules: a stable id, name, description, homepage, and how the technology is detected (files, extensions, dependencies, content of dedicated files) |
| `config/categories.yaml` | the categories and whether their technologies are components |
| `config/ecosystems.yaml` | the ecosystems and the technologies that belong to them |
| `identities/*.yaml` | names and CPEs of delivered binaries |
| `curations/*.yaml` | licences and creators packages state wrongly or not at all |
| `ruleset.yaml` | settings of the dataset, such as the oldest engine version that interprets every rule |
| `schemas/` | JSON Schemas of every file above, and of a release archive's `manifest.json` |
| `docs/` | documentation: [using the data](docs/usage/index.md), [what it means](docs/design/index.md) |

A rule:

```yaml
tech: mydb                          # stable id: never renamed or removed
name: MyDB
description: Embedded key-value database for Go applications.
url: https://example.org/mydb
dependencies:
  - type: golang                    # the package ecosystem
    name: example.org/mydb
    example: example.org/mydb       # a package the row matches
files: [mydb.conf]                  # a file that shows the technology
```

A rule's `content` patterns read only dedicated files (a build or project file,
a manifest), never ordinary source files. A rule's `tech` id is stable: a
technology that must be renamed keeps its old id in `aliases`. A rule without
any detection is a catalog entry: a stable id and description for a technology
that is named rather than detected.

## Releases

A release's version says how current the data is: calendar versions
`YYYY.MM.DD`, a further release on the same day `.1`, `.2`. Compatibility is
stated apart, by `min_engine_version` in `ruleset.yaml`.

| What | Convention |
|---|---|
| tag | `v2026.12.01` |
| assets | `ruleset-2026.12.01.tar.gz` (the YAML files and a `manifest.json`) and `ruleset-2026.12.01.tar.gz.sha256` |

A version is never published twice; a pre-release is how a release is tried
and is not meant for general use; releases are immutable once published. The
newest commit of `main` is the unreleased state.

## Checking

```bash
scripts/check.sh    # every file against its schema, and the references between files (needs uv)
```

With VS Code and its YAML extension, `.vscode/settings.json` maps the schemas to
the files: fields are completed and checked while editing.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md); agents read [AGENTS.md](AGENTS.md).

## Licence

Apache-2.0, see [LICENSE](LICENSE) and [NOTICE](NOTICE).
