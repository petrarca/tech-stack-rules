---
type: Design Overview
title: tech-stack-rules design
description: The concepts of the dataset -- its entities, how detection works, what stays stable -- and how they fit together.
tags: [tech-stack-rules, design]
---

# tech-stack-rules design

The dataset answers two questions about a code base or a delivery: *which
technologies does it use* and *what are its binaries*. It is data only; an
engine that reads it does the scanning.

| Concept | What it covers |
|---|---|
| [Data model](data-model.md) | the entities -- rule, category, ecosystem, identity, curation -- and how they refer to each other |
| [Detection](detection.md) | what each signal of a rule means, and why content patterns are restricted |
| [Identity and stability](identity-and-stability.md) | stable ids, aliases, catalog entries, extensions that add, replace or switch off |
| [Versions and releases](versions-and-releases.md) | release archives, versions, compatibility with engines |
