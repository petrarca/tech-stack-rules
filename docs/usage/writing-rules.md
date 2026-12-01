---
type: Guide
title: Writing rules
description: How to add or change a technology rule, an identity or a curation, and how to check the change.
tags: [tech-stack-rules, usage, contributing]
---

# Writing rules

## A technology rule

One file per technology, `techs/<category>/<tech>.yaml`; the category is the
folder, one of `config/categories.yaml`.

```yaml
tech: mydb                          # stable id: never renamed or removed
name: MyDB
description: Embedded key-value database for Go applications.
url: https://example.org/mydb       # optional: the official homepage or repository
aliases: [My DB]                    # optional: other names, former ids
dependencies:
  - type: golang                    # the package ecosystem
    name: example.org/mydb
    example: example.org/mydb       # a package the row matches
files: [mydb.conf]                  # file or directory names
extensions: [.mydb]                 # file extensions
dotenv: [MYDB_]                     # part of a variable name in .env.example files
content:                            # patterns in dedicated files only
  - pattern: 'mydb\s*='
    files: [settings.toml]
```

Every field is described in [`schemas/rule.schema.json`](../../schemas/rule.schema.json);
an editor with a YAML language server (VS Code with the YAML extension, using
`.vscode/settings.json`) completes and checks them while you type.

### Rules for the content

- **`description`** is required: one factual sentence -- what it is (library,
  framework, service, database, standard, tool, language) and its ecosystem or
  purpose. No marketing words, no version numbers.
- **`url`** only where it is certainly the official homepage or source
  repository; better none than a guessed one.
- **`tech` ids are stable.** Others refer to them. A technology that must be
  renamed keeps its old id in `aliases`.
- **Prefer cheap signals.** A dependency row or a file name reads nothing;
  a `content` pattern reads a file. Content patterns read only dedicated files
  -- a build or project file, a manifest -- never ordinary source files.
- **A `/regex/` dependency name** carries an `example` it matches. `maven` and
  `gradle` names are `group:artifact`.
- A rule that detects nothing is a **catalog entry**: a stable id with a name,
  category and description, for a technology that is named rather than
  detected.
- **Only public knowledge.** Nothing about an organisation's own systems,
  customers, hosts, registries or packages -- in files, commit messages, pull
  requests or issues. That belongs in an organisation's own extension.

## Identities and curations

- `identities/*.yaml`: what a delivered binary that matches is. Every entry has
  a stable `id`; a CPE only where it is checked against the NVD's CPE
  dictionary.
- `curations/*.yaml`: a licence or creator a package states wrongly or not at
  all; always with a `reason`.

## Check the change

```bash
scripts/check.sh
```

It checks every file against its schema and the references between files:
unique ids and aliases, existing categories, ecosystems naming existing
technologies, unique identity ids. It needs [uv](https://docs.astral.sh/uv/),
which fetches the checkers. The same check runs on every pull request.

An engine that reads this dataset may check more of the meaning, for example
that every dependency `example` matches its row.
