# Curations

Facts a package states wrongly or not at all -- its licence, its creator -- for
every product that uses it. A YAML file here holds a list:

```yaml
- purl: pkg:npm/example-lib          # without a version: every version
  license: MIT                        # an SPDX expression
  manufacturer: {name: Example Org, url: https://example.org}
  reason: the package states no licence; its repository's LICENSE is MIT
```

A project's own curations take precedence over these for the same package.
