---
type: Concept
title: Data model
description: The entities of the dataset and how they refer to each other.
tags: [tech-stack-rules, design, data-model]
implementation: implemented
---

# Data model

```
categories.yaml          techs/<category>/<tech>.yaml          ecosystems.yaml
  category  1 ---------- n  rule (tech id)  n ------------- n  ecosystem
  is_component                 name, description, url             component_types
  is_primary_tech              aliases                            techs
  create_edges                 signals (see Detection)            languages

identities/*.yaml   identity: a delivered binary -> name, version, CPE
curations/*.yaml    curation: a package (purl) -> licence, creator
```

## Rule

A technology: its stable id (`tech`), display name, a one-sentence
description, optionally its official URL and other names (`aliases`), and the
signals that recognise it ([Detection](detection.md)). Its category is the
folder it is in. A rule may override its category's `is_component` and
`is_primary_tech`.

## Category

How the technologies of a category count by default:

- `is_component`: a detection becomes a component of its own -- a database,
  a message broker, a hosting service -- rather than a property of the code
  that uses it.
- `is_primary_tech`: it counts among the technologies an application is built
  with (a framework, a runtime), rather than only in the full inventory.
- `create_edges`: a component of this category is linked to the component it
  was found in.

The two first are independent: Docker is a component but not a primary
technology; a web framework is a primary technology but not a component.

## Ecosystem

A platform family -- JVM, .NET, Node.js, Python -- recognised by, in order of
strength, the component types (package managers, build systems), the
technologies, and the languages found. A code base can belong to several.

## Identity

What a delivered binary is, where its own text is wrong or silent: matched by
product name, company, file name or a pattern in its bytes, it gets a name, a
version taken by a regular expression, a CPE checked against the NVD's
dictionary, and its dependencies when known.

## Curation

A licence or creator a package states wrongly or not at all, keyed by its
Package URL (all versions, or a pattern), with the reason. A consumer's own
curations take precedence.

## Keys

Every entry has a key, used to refer to it and to [extend or
override](identity-and-stability.md) it: a rule's `tech`, an identity's `id`,
a curation's `purl`, a category's or ecosystem's `name`.
