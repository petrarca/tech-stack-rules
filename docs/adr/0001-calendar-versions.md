---
type: ADR
title: Calendar versions for releases
description: Releases are versioned YYYY.MM.DD[.N]; compatibility with engines is stated by min_engine_version and capabilities, not by the version.
tags: [tech-stack-rules, adr, releases]
decision: accepted
---

# 0001 Calendar versions for releases

## Context

The dataset changes by small, frequent additions: a new rule, a corrected
description, a curation. A consumer wants to know two things about a release:
how current it is, and whether its engine can read it.

## Decision

Releases are versioned `YYYY.MM.DD`, with `.1`, `.2` for further releases on
the same day; the tag is `v<version>`. Whether an engine can read a release is
stated apart: `min_engine_version` and the manifest's `capabilities` and
`format`.

## Alternatives

| Option | Why not |
|---|---|
| Semantic versions | Almost every change would be a minor version; "breaking" has no clear meaning for data, and the version would still not say which engine reads it |
| A running number | Says nothing about how current the data is |

## Consequences

A version is never published twice. Consumers compare versions as dotted
numbers. A release that needs a newer engine says so in its manifest, and an
older engine keeps using the newest release it meets.
