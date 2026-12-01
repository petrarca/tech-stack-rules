---
type: Concept
title: Versions and releases
description: How the dataset is released, how its versions read, and how compatibility with engines is stated.
tags: [tech-stack-rules, design, releases]
implementation: implemented
---

# Versions and releases

A release is a reproducible archive of the dataset with a manifest, published
as a GitHub release ([reading the dataset](../usage/reading-the-dataset.md#releases)).

## A version says how current, not how compatible

Versions are calendar versions, `YYYY.MM.DD`, then `.1`, `.2` on the same day
([ADR 0001](../adr/0001-calendar-versions.md)). Compatibility is stated apart:

- `min_engine_version` -- the oldest engine version that interprets every
  rule -- in `ruleset.yaml` and in each archive's manifest;
- the manifest's `capabilities` -- the content and dependency types the rules
  use -- which an engine checks against what it implements;
- the manifest's `format`, the archive layout's own version.

An engine that does not meet a release takes an older one.

## Publishing

- A version is never published twice: two archives under one version would
  make "newest" ambiguous.
- Releases are immutable once published.
- A pre-release is how a release is tried; it is not meant for general use and
  never becomes "latest".
- The newest commit of `main` is the unreleased state, for those who want rule
  changes before a release.
