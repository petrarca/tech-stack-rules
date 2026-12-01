---
type: Guide
title: Reading the dataset
description: The files, the release archive and its manifest, and how a consumer finds and verifies the newest release.
tags: [tech-stack-rules, usage, releases]
---

# Reading the dataset

## The files

| Path | Content | Schema |
|---|---|---|
| `techs/<category>/<tech>.yaml` | one technology rule per file | [`rule`](../../schemas/rule.schema.json) |
| `config/categories.yaml` | the categories and their defaults | [`categories`](../../schemas/categories.schema.json) |
| `config/ecosystems.yaml` | platform families | [`ecosystems`](../../schemas/ecosystems.schema.json) |
| `identities/*.yaml` | names and CPEs of delivered binaries | [`identities`](../../schemas/identities.schema.json) |
| `curations/*.yaml` | corrected licence and creator facts of packages | [`curations`](../../schemas/curations.schema.json) |
| `ruleset.yaml` | settings of the dataset | [`ruleset`](../../schemas/ruleset.schema.json) |

All files are YAML. A file's category is the folder it is in. What the
entries mean is in [the data model](../design/data-model.md) and
[detection](../design/detection.md).

## Releases

Each release is a GitHub release with the tag `v<version>` and two assets:

| Asset | Content |
|---|---|
| `ruleset-<version>.tar.gz` | the folders above, plus `manifest.json` ([schema](../../schemas/manifest.schema.json)) |
| `ruleset-<version>.tar.gz.sha256` | the archive's SHA-256, as `sha256sum` writes it |

Versions are calendar versions, `YYYY.MM.DD`, `.1`, `.2` for a further release on
the same day ([why](../adr/0001-calendar-versions.md)). Releases are immutable;
a version is never published twice; pre-releases are trials, not for general
use.

The archive is reproducible: entries sorted, no timestamps, so the same files
give the same bytes.

### Find and verify the newest release

Without the GitHub API (no token, no rate limit):

```bash
# the tag of the newest release that is neither a draft nor a pre-release
curl -sI https://github.com/petrarca/tech-stack-rules/releases/latest | grep -i '^location:'
# -> .../releases/tag/v2026.12.01.1

V=2026.12.01.1
base=https://github.com/petrarca/tech-stack-rules/releases/download/v$V
curl -fsSLO "$base/ruleset-$V.tar.gz" -O "$base/ruleset-$V.tar.gz.sha256"
sha256sum -c "ruleset-$V.tar.gz.sha256"
```

A consumer that caches archives by their digest downloads an archive only when
the `.sha256` names one it lacks.

### The manifest

`manifest.json` states the name (`public`), version, format, the oldest engine
version that interprets every rule (`min_engine_version`), the commit it was
built from, a `content_digest` over the files (independent of the tar
encoding), counts, and the `capabilities`: the content and dependency types
the rules use. A consumer that lacks one of them should refuse the archive
rather than detect less without saying so.

## The unreleased state

The newest commit of `main` is the unreleased state; `ruleset.yaml` states its
`min_engine_version`. Read it from a checkout or from GitHub's archive of the
commit, and validate it as a release is validated, since no release build
checked it.
