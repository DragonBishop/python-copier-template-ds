# Commands for developing this Copier template. Run `just` to list them.

all_structure := '["data", "visualization", "features", "models", "notebooks", "reports"]'
all_tooling := '["github_actions", "releases", "rumdl", "renovate", "semgrep", "pypi", "image", "bats"]'

# list commands
default:
  @just --list --unsorted

# --- This repo ---

# install the dev tools
setup:
  uv sync --group dev --locked

# lint this repo's markdown, YAML and Jinja templates
lint:
  uv run rumdl check .
  uv run yamllint .
  uv run j2lint template -i jinja-statements-delimiter single-statement-per-line jinja-statements-indentation

# fix markdown formatting
fmt:
  uv run rumdl fmt .

# check this repo's and the generated projects' Renovate configs (needs Node.js)
check-renovate:
  #!/usr/bin/env bash
  set -euo pipefail
  scratch=$(mktemp -d)
  trap 'rm -rf "$scratch"' EXIT
  cp "template/.github/{% if 'renovate' in tooling %}renovate.json{% endif %}" "$scratch/renovate.json"
  npx --yes --package renovate -- renovate-config-validator --strict .github/renovate.json "$scratch/renovate.json"

# show the changelog entries the next release will get
changelog:
  uvx git-cliff --config .github/cliff.toml --unreleased --strip all --github-repo "$(git remote get-url origin | sed -E 's#.*github\.com[:/]##; s#\.git$##')"

# --- Testing the template ---

# render every ctt.toml variant into a fresh .ctt/
render: clean
  uv run ctt

# render every variant, then lint and test each one
test: render
  #!/usr/bin/env bash
  set -euo pipefail
  for dir in .ctt/*/; do
    echo "== $dir"
    just test-project "$dir"
  done

# lint and test one generated project
test-project dir:
  #!/usr/bin/env bash
  set -euo pipefail
  cd "{{ dir }}"
  uv sync --group lint
  uv run ruff format --check --diff .
  uv run ruff check .
  uv sync --all-extras --all-groups
  uv run pytest
  if grep -q '^test-bats:' justfile; then
    [ -d .git ] || git init -q -b main
    just test-bats
  fi

# check that a project from the latest release updates to this working tree without conflicts
test-update:
  #!/usr/bin/env bash
  set -euo pipefail
  tag=$(git describe --tags --abbrev=0)
  scratch=$(mktemp -d)
  trap 'rm -rf "$scratch"' EXIT
  project="$scratch/project"
  uv run copier copy --quiet --trust --skip-tasks --defaults --vcs-ref "$tag" \
    -d project_name="Update Test" -d 'structure={{ all_structure }}' -d 'tooling={{ all_tooling }}' \
    "$PWD" "$project"
  git -C "$project" init -q -b main
  git -C "$project" add -A
  git -C "$project" -c user.name=test -c user.email=test@example.invalid commit -qm "copy $tag"
  uv run copier update --quiet --trust --skip-tasks --defaults --vcs-ref HEAD --conflict inline "$project"
  conflicts=$(git -C "$project" diff --name-only --diff-filter=U)
  if [ -n "$conflicts" ]; then
    printf 'Updating a %s project conflicts in:\n%s\n' "$tag" "$conflicts" >&2
    exit 1
  fi
  echo "A $tag project updates to this working tree without conflicts."

# delete the rendered variants
clean:
  rm -rf .ctt

# --- Generated projects ---

# create a project from this working tree, e.g. just new ../demo -d project_name="Demo"
new dest *answers:
  uv run copier copy --trust --vcs-ref HEAD {{ answers }} "$PWD" "{{ dest }}"

# update a generated project to the latest template release
update project:
  uv run copier update --trust --defaults --conflict inline "{{ project }}"
