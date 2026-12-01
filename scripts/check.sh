#!/usr/bin/env bash
#
# Checks the dataset: every file against its JSON Schema (schemas/), then the
# references between files (scripts/check_refs.py). Needs uv
# (https://docs.astral.sh/uv/); it fetches the checkers itself.
#
#   scripts/check.sh
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

CHECK_JSONSCHEMA="check-jsonschema==0.40.0"
check() { uvx --quiet "$CHECK_JSONSCHEMA" --schemafile "schemas/$1" "${@:2}"; }

uvx --quiet "$CHECK_JSONSCHEMA" --check-metaschema schemas/*.json
find techs -name '*.yaml' -print0 | xargs -0 uvx --quiet "$CHECK_JSONSCHEMA" --schemafile schemas/rule.schema.json
check categories.schema.json config/categories.yaml
check ecosystems.schema.json config/ecosystems.yaml
check ruleset.schema.json ruleset.yaml
check identities.schema.json identities/*.yaml
curations=(curations/*.yaml)
if [ -e "${curations[0]}" ]; then
  check curations.schema.json "${curations[@]}"
fi
uv run --quiet scripts/check_refs.py
