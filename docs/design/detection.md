---
type: Concept
title: Detection
description: What each signal of a rule means, and why reading file contents is restricted to dedicated files.
tags: [tech-stack-rules, design, detection]
implementation: implemented
---

# Detection

A rule recognises a technology by any of its signals; one is enough.

| Signal | Matches | Cost |
|---|---|---|
| `dependencies` | a package of an ecosystem (`npm`, `pypi`, `maven`, ...) declared by the code base: a name, or a `/regular expression/` with an `example` it matches | none: package manifests are read anyway |
| `files` | a file or directory name | none: the file tree is listed anyway |
| `extensions` | a file extension | none |
| `dotenv` | part of a variable name in `.env.example` files | small |
| `content` | a regular expression, or a JSON, YAML or XML path with an expected value, in the content of dedicated files | reads files |

## Content only in dedicated files

Reading file contents is the expensive part of a scan. A content pattern
therefore reads only dedicated files -- a build or project file, a manifest,
named by the pattern's or the rule's `files` or by a project-file extension
(`.csproj`, `.vcxproj`) -- never ordinary source files (`.js`, `.py`, `.java`).
Where a dependency row or a file name identifies a technology, it is preferred:
it reads nothing.

## Dependency types

A dependency row's `type` is the package ecosystem the engine reads; the
allowed values are the enum in [`rule.schema.json`](../../schemas/rule.schema.json).
`maven` and `gradle` names are `group:artifact`. A row with a regular
expression carries an `example`, so the expression is tested by the check, not
first in a scan.

## Catalog entries

A rule with no signal at all is a catalog entry: a stable id, name, category
and description for a technology that is named -- by a configuration, an
ecosystem, a report -- rather than detected.
