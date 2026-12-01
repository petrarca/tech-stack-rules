# Contributing to tech-stack-rules

This repository is data: what is known about software technologies, in YAML.
Every change goes through a pull request.

1. Read [Writing rules](docs/usage/writing-rules.md): the rule format, what a
   good description and URL are, and why content patterns read only dedicated
   files. Every field is described in [`schemas/`](schemas/).
2. Make the change.
3. Run the check; it must report no errors:

   ```bash
   scripts/check.sh
   ```

4. Open a pull request. CI runs the same check.

## Only public knowledge

Everything here is public. Rules, identities and curations name public
technologies and packages only. Nothing about an organisation's own systems,
customers, internal hosts, registries or packages belongs here -- that goes into
an organisation's own extension or fork
([extensions](docs/design/identity-and-stability.md#extensions)). The same
holds for commit messages, pull requests and issues.

## Licence

Contributions are made under the Apache License 2.0 ([LICENSE](LICENSE)).
