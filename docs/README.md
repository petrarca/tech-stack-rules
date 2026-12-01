---
okf_version: "0.2"
about: dataset:tech-stack-rules
---

# tech-stack-rules documentation

An [OKF](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md)
bundle: markdown with YAML frontmatter, for people and for agents.

| Folder | For | Start with |
|---|---|---|
| [usage/](usage/index.md) | tools and people that read the data or change it | [reading the dataset](usage/reading-the-dataset.md), [writing rules](usage/writing-rules.md) |
| [design/](design/index.md) | maintainers: what the data means and why it is shaped so | [data model](design/data-model.md) |
| [adr/](adr/index.md) | everyone: the decisions behind the format | [calendar versions](adr/0001-calendar-versions.md) |

The machine-readable contract of every file is in [`/schemas`](../schemas):
JSON Schemas (draft 2020-12) that also describe each field.
