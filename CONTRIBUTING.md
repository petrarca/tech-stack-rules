# Contributing to tech-stack-rules

This repository is data: what is known about software technologies, in YAML.
Every change goes through a pull request and is checked against the format
below before it is merged.

## What a valid change is

- Every file decodes strictly: no unknown fields.
- A dependency row names a package ecosystem (`npm`, `python`, `maven`,
  `gradle`, `golang`, `nuget`, `cargo`, `ruby`, `php`, ...); `maven` and `gradle`
  names are `group:artifact`.
- A `/regex/` name compiles and carries an `example` it matches.
- A `content` pattern is scoped to dedicated files (`files:` or a project-file
  extension).
- The category exists in `config/categories.yaml`.
- `tech` ids and aliases are unique; identities have a unique `id`; curations
  name a package URL and give a `reason`.
- A `url` is https.

## A technology rule

One file per technology, `techs/<category>/<tech>.yaml`:

```yaml
tech: mydb                          # stable id: never renamed or removed
name: MyDB
description: Embedded key-value database for Go applications.
url: https://example.org/mydb       # optional: the official homepage or repository
dependencies:
  - type: golang
    name: example.org/mydb
    example: example.org/mydb      # a package the row matches
files: [mydb.conf]
```

- **`description`** is required: one factual sentence -- what it is (library,
  framework, service, database, standard, tool, language) and its ecosystem or
  purpose. Neutral, no marketing words, no version numbers.
- **`url`** only where it is certainly the official homepage or source
  repository; better none than a guessed one.
- **`tech` ids are stable.** Configurations and extensions refer to them. A
  technology that must be renamed keeps its old id in `aliases`.
- **Content patterns read only dedicated files** -- a build or project file, a
  manifest (`files: [CMakeLists.txt]`, `extensions: [.vcxproj]`) --, never
  ordinary source files: reading file contents is the expensive part of a scan.
  Prefer a dependency row or a file name where one suffices; they read nothing.
- A rule that detects nothing is a **catalog entry**: a stable id with a name,
  category and description, for technologies that are named rather than
  detected.

## Identities and curations

- `identities/*.yaml`: names and CPEs of delivered binaries; every entry has a
  stable `id`, and a CPE only where it is checked against the NVD.
- `curations/*.yaml`: licences and creators packages state wrongly or not at
  all; give the `reason`.

## Only public knowledge

Everything here is public. Rules, identities and curations name public
technologies and packages only. Nothing about an organisation's own systems,
customers, internal hosts, registries or packages belongs here -- that goes into
an organisation's own extension or fork. The same holds for commit messages,
pull requests and issues.

## Licence

Contributions are made under the Apache License 2.0 ([LICENSE](LICENSE)).
