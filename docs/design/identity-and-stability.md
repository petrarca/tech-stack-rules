---
type: Concept
title: Identity and stability
description: Why ids never change, how aliases and catalog entries work, and how an extension adds, replaces or switches off entries.
tags: [tech-stack-rules, design, extensions]
implementation: implemented
---

# Identity and stability

## Ids never change

A rule's `tech` id is referred to from outside the dataset: configurations
that name technologies, reports and inventories that store them, extensions
that override them. So an id is never renamed or removed. A technology whose
name changes keeps its id and gets the new name in `name`; a former id goes
into `aliases`, so a lookup by the old key still finds it. A technology that is
no longer detected stays as a catalog entry.

## Extensions

The public dataset is one layer. An organisation lays its own rulesets over it
-- its internal frameworks, its vendors' products, its curations -- without
changing this repository. An extension has the same layout but no
`config/categories.yaml` or `config/ecosystems.yaml` of its own. Per key
([data model](data-model.md#keys)) a layer:

| Does | How |
|---|---|
| adds an entry | a key the layer beneath lacks |
| replaces an entry | the same key; the entry is replaced whole, not merged field by field |
| switches an entry off | the same key with `disabled: true` and nothing else |

Layers apply in order; the last one wins. Knowledge about one organisation
belongs in its extension, never in this dataset.
