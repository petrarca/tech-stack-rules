# AGENTS.md

Guidance for AI coding agents working in this repository.

## What this is

An open dataset about software technologies, as YAML: detection rules,
categories, ecosystems, binary identities and curations. No code beyond the
check scripts. The documentation is an OKF bundle in [`docs/`](docs/README.md);
every file's format is a JSON Schema in [`schemas/`](schemas/).

| Path | Content | Schema |
|---|---|---|
| `techs/<category>/<tech>.yaml` | one technology per file; the folder is the category | `schemas/rule.schema.json` |
| `config/categories.yaml` | categories and their defaults | `schemas/categories.schema.json` |
| `config/ecosystems.yaml` | platform families | `schemas/ecosystems.schema.json` |
| `identities/*.yaml` | delivered binaries: name, version, CPE | `schemas/identities.schema.json` |
| `curations/*.yaml` | corrected licence/creator facts of packages | `schemas/curations.schema.json` |
| `ruleset.yaml` | dataset settings (`min_engine_version`) | `schemas/ruleset.schema.json` |

Read [docs/usage/writing-rules.md](docs/usage/writing-rules.md) before changing
a rule, and [docs/design/data-model.md](docs/design/data-model.md) for what the
fields mean.

## Invariants

- **A `tech` id is never renamed or removed.** A renamed technology keeps its
  id; a former id goes into `aliases`. The same holds for identity `id`s.
- **`description` is required**: one factual sentence (what it is, its
  ecosystem or purpose); no marketing words, no version numbers.
- **`url` only when certain** it is the official homepage or repository.
- **`content` patterns read only dedicated files** (build/project files,
  manifests), never ordinary source extensions. Prefer a dependency row or a
  file name.
- **A `/regex/` dependency name has an `example`** it matches; `maven` and
  `gradle` names are `group:artifact`.
- **A CPE only when checked** against the NVD's CPE dictionary.
- **Only public knowledge.** Never add anything about a specific organisation:
  internal systems, customers, hosts, registries, package names, paths -- not in
  files, commit messages, pull requests or issues.
- **Stay neutral.** The dataset serves any technology scanner; do not name or
  link a particular consumer tool in files or docs.
- No emojis.

## Check every change

```bash
scripts/check.sh    # schemas + cross-file references; needs uv
```

It must pass with 0 errors; CI runs it on every pull request.

## Commits and releases

- Conventional commit prefixes: `feat:` (new or extended rules), `fix:` (a wrong
  rule or fact), `docs:`, `chore:`. Short messages.
- Never push or release without the maintainer's instruction.
- Releases: tag `v<YYYY.MM.DD>` (`.N` for a further one that day), assets
  `ruleset-<version>.tar.gz` and its `.sha256`; immutable; a version is never
  published twice ([docs/design/versions-and-releases.md](docs/design/versions-and-releases.md)).
