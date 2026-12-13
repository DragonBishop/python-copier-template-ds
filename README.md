# Python Copier Template for Data Science

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Copier](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-orange.json)](https://github.com/copier-org/copier)

This is a template to generate a data science focused python project built with [Copier](https://github.com/copier-org/copier). It is based on the template created by Felix G. Williams, which you can find at [https://github.com/felixgwilliams/python-copier-template-ds/tree/main](https://github.com/felixgwilliams/python-copier-template-ds/tree/main). It borrows the report and notebook scaffolding of the Cookiecutter Data Science template and swaps its `pip`/`make` workflow for `uv` and `just`. Every project gets an installable module under `src/`; its subpackages, notebooks, and reports are opt-in. The generated project has no data folder; store data elsewhere, e.g. Kaggle.

Get started with the following command:

```shell
copier copy https://github.com/DragonBishop/python-copier-template-ds.git path/to/destination
```

## Table of Contents

* [Template Options](#template-options)
* [Features](#features)
  * [Project Structure](#project-structure)
  * [just](#just)
  * [uv](#uv)
  * [nbwipers](#nbwipers)
  * [pytest](#pytest)
  * [bats](#bats)
  * [prek](#prek)
  * [Github Actions](#github-actions)
  * [Commits and PRs](#commits-and-prs)
* [Development](#development)
* [Repository Structure](#repository-structure)
  * [File Descriptions](#file-descriptions)

---

## Template Options

These `copier.yml` questions shape the generated project's structure:

| Question | Type | Default | Effect |
| --- | --- | --- | --- |
| `project_name` | `str` | none | Proper Case, e.g. `My Project` or `2026 Oil Crisis`. Used as-is in titles; its snake_case form (`my_project`) names the package, module, and repo. |
| `module_name` | `str` | snake_case `project_name` | Asked only when the snake_case form isn't a valid module name, e.g. `2026_oil_crisis`. Lowercase letters, digits, and underscores, not starting with a digit. |
| `structure` | multi-select | `data`, `visualization`, `notebooks`, `reports` | `data`/`visualization`/`features`/`models` add subpackages to `src/{{module_name}}/`; `features` or `models` switch the README to data-science wording. `notebooks` adds starter notebooks; `reports` adds a write-up, cleaning log, and `figures/`. |
| `python_version` | `str` | `3.14.7` | Pinned in `.python-version` and `requires-python`. |
| `tooling` | multi-select | `github_actions`, `releases`, `rumdl`, `renovate` | `github_actions`: lint/test workflows. `releases`: release-please + git-cliff, plus commit lint ([Commits and PRs](#commits-and-prs)). `rumdl`: markdown linting. `renovate`: weekly dependency PRs ([Renovate app](https://github.com/apps/renovate) required; Python patches only). `semgrep`: Semgrep scan on pushes, PRs, and manual runs with your Semgrep AppSec Platform policies (`SEMGREP_APP_TOKEN` secret required). `pypi`: publishes to PyPI when a release is published. `image`: adds a `Containerfile` and pushes its image to ghcr.io when a release is published. `bats`: adds `tests/bats/justfile.bats` and `just test-bats` ([bats](#bats)). `releases` and `semgrep` need `github_actions`; `pypi` and `image` need `releases`. |

`Containerfile`, `notebooks/`, `reports/`, `src/`, and `tests/` are one-time scaffolding: `copier update` won't re-create or overwrite them once they exist.

### Upgrading from v1

v2 replaces `project_type`, `include_*`, `github_actions`, `use_rumdl`, and `publish_to_pypi` with `structure` and `tooling`, always generates a module, and derives `module_name` from `project_name`. `copier update --trust --defaults` maps old answers automatically (`data_science` → `features` + `models`; `github_actions` → `github_actions` + `releases`; `publish_to_pypi` → `pypi`; `renovate` added). `project_name` must now be Proper Case, so pass it at update time: `-d "project_name=My Project"`.

Projects generated with `include_module: false` need two manual steps after updating, since `copier update` never touches `src/`: move `src/<folder>/` into `src/<module_name>/<folder>/` with an `__init__.py` in each, and add `src/<module_name>/__init__.py` containing `__version__ = "<current version>"`. Then run `uv lock`.

---

## Features

### Project structure

Most work happens in Jupyter notebooks.
`src/` holds an installable package with the functions and scripts shared across notebooks.
Unit tests use [Pytest](https://docs.pytest.org/en/stable/).

### [just](https://github.com/casey/just)

`just` is a command runner for project-specific commands.
Run all the setup commands listed below with:

```shell
just setup
```

### [uv](https://github.com/astral-sh/uv)

[uv](https://github.com/astral-sh/uv) manages packages and the project environment.
Set up the environment with

```shell
uv sync --all-groups --all-extras
```

### [nbwipers](https://github.com/felixgwilliams/nbwipers)

`nbwipers` cleans Jupyter notebooks as they're committed.
Set it up as a git filter with the following command.

```shell
uv run nbwipers install local
```

### [pytest](https://docs.pytest.org/en/stable/)

`pytest` runs the unit tests with coverage.

### [bats](https://github.com/bats-core/bats-core)

With `bats` in `tooling`, `tests/bats/justfile.bats` runs the `justfile` recipes in a temporary copy of the project and checks the results. Install bats 1.5 or later, then run

```shell
just test-bats
```

### [prek](https://github.com/j178/prek)

`prek` runs checks on your files before each commit. It's a Rust reimplementation of [pre-commit](https://github.com/pre-commit/pre-commit) and reads the same `.pre-commit-config.yaml` format. Set it up with

```shell
prek install --prepare-hooks
```

The configuration is stored in `.pre-commit-config.yaml`, and includes basic file hygiene and `ruff` check/format. When `tooling` includes `rumdl`, it also includes markdown linting with [rumdl](https://github.com/rvben/rumdl).

### Github Actions

Optional GitHub workflows: a `lint` job that runs `ruff check` and `ruff format --check` and a `tests` job that runs `pytest`, plus `just test-bats` with `bats` (`github_actions`); a `release` workflow that versions with [release-please](https://github.com/googleapis/release-please) and commits a [git-cliff](https://github.com/orhun/git-cliff) `CHANGELOG.md` onto each release PR (`releases`); a Semgrep scan (`semgrep`); and an `image` workflow that builds `Containerfile` and pushes `ghcr.io/<owner>/<repo>:<version>` on each published release (`image`). `.yaml` issue templates are included.

The `release` workflow authenticates release-please with a GitHub App: install a GitHub App with `Contents: Read and write` and `Pull requests: Read and write` permissions on the generated repo, then set two repository secrets: `RELEASE_PLEASE_APP_CLIENT_ID` and `RELEASE_PLEASE_APP_PRIVATE_KEY`.

### Commits and PRs

A generated project's PRs must pass these checks:

* **`lint` and `tests`** (`github_actions`): ruff and pytest must pass, plus the justfile tests with `bats`. With `releases`, `tests` is skipped on release-please PRs that only change version files and `CHANGELOG.md`.
* **Commit lint** (`releases`): every non-merge commit subject in the PR must be a [Conventional Commit](https://www.conventionalcommits.org/), `type(scope)!: description`, with `type` one of `feat`, `fix`, `docs`, `refactor`, `test`, `build`, `ci`, `chore`, or `revert`. release-please versions from the same messages: `feat` bumps the minor version, `fix` the patch, and `!` or a `BREAKING CHANGE:` footer the major. Renovate (`renovate`) writes semantic `build(deps)` commits, so its PRs pass. `build(deps)` commits appear in the changelog's Dependencies section, one line per updated package, and do not cut a release on their own.
* **Semgrep** (`semgrep`): any finding fails the PR.

Squash merges replace a PR's commits with one commit titled after the PR, which the lint never checks. If you squash, give PRs Conventional Commit titles, or turn off squash merging:

```shell
gh api -X PATCH repos/{owner}/{repo} -F allow_squash_merge=false
```

---

## Development

The `justfile` at the root holds the commands for developing this template. Run `just` to list them. Set up the dev tools with

```shell
just setup
```

which installs [Copier](https://github.com/copier-org/copier), [copier-template-tester](https://github.com/KyleKing/copier-template-tester) (`ctt`), [rumdl](https://github.com/rvben/rumdl), [yamllint](https://github.com/adrienverge/yamllint), and [j2lint](https://github.com/aristanetworks/j2lint).

| Command | Use it to |
| --- | --- |
| `just lint` | Lint this repository's markdown, YAML, and the Jinja templates under `template/`. |
| `just fmt` | Fix markdown formatting. |
| `just check-renovate` | Validate this repository's `renovate.json` and the one generated projects get. Needs Node.js. |
| `just changelog` | Preview the changelog entries the next release will get. |
| `just render` | Render every `ctt.toml` variant into `.ctt/`. |
| `just test` | Render every variant, then run `ruff`, `pytest`, and `just test-bats` against each one. |
| `just test-project <dir>` | Lint and test one generated project. |
| `just test-update` | Check that a project generated at the latest release updates to the working tree without conflicts. |
| `just clean` | Delete the rendered variants. |
| `just new <dest> [answers]` | Create a project from the working tree, e.g. `just new ../demo -d project_name="Demo"`. |
| `just update <project>` | Update a generated project to the latest template release. |

CI runs `just lint` (`lint.yml`) and `just test` and `just test-update` (`test-template.yml`). `semgrep.yml` scans the repo on PRs, pushes to `main`, and manual runs.

---

## Repository Structure

```text
├── .github/
│   ├── ISSUE_TEMPLATE/                          # Bug/documentation/feature/tech-debt issue forms
│   └── workflows/
│       ├── lint.yml                             # rumdl + yamllint + j2lint on this repo's own files
│       ├── test-template.yml                    # renders every ctt.toml variant, then ruff/pytest/bats against each
│       ├── semgrep.yml                          # Semgrep scan on pushes, PRs, and manual runs
│       └── release.yml                          # commit lint + release-please + git-cliff changelog
├── template/                                    # _subdirectory in copier.yml; everything Copier renders
│   ├── {{ _copier_conf.answers_file }}.jinja    # writes .copier-answers.yml into the generated project
│   ├── .github/
│   │   ├── ISSUE_TEMPLATE/                      # copied as-is into generated projects
│   │   └── {% if 'github_actions' in tooling %}workflows{% endif %}/
│   │       ├── lint.yml
│   │       ├── tests.yml.jinja
│   │       ├── {% if 'releases' in tooling %}release.yml{% endif %}
│   │       ├── {% if 'semgrep' in tooling %}semgrep.yml{% endif %}
│   │       ├── {% if 'pypi' in tooling %}publish.yml{% endif %}
│   │       └── {% if 'image' in tooling %}image.yml{% endif %}
│   ├── {% if 'image' in tooling %}Containerfile{% endif %}.jinja
│   ├── {% if 'releases' in tooling %}cliff.toml{% endif %}
│   ├── {% if 'releases' in tooling %}release-please-config.json{% endif %}.jinja
│   ├── {% if 'releases' in tooling %}.release-please-manifest.json{% endif %}
│   ├── {% if 'renovate' in tooling %}renovate.json{% endif %}
│   ├── {% if 'notebooks' in structure %}notebooks{% endif %}/
│   │   ├── data_analysis_notebook.ipynb.jinja
│   │   └── data_processing_notebook.ipynb.jinja
│   ├── {% if 'reports' in structure %}reports{% endif %}/
│   │   ├── cleaning_log.md.jinja
│   │   ├── REPORT.md.jinja
│   │   └── figures/
│   ├── README.md.jinja
│   ├── data/
│   │   └── .gitignore
│   ├── src/
│   │   └── {{module_name}}/                     # installable package, always generated
│   │       ├── {% if 'data' in structure %}data{% endif %}/
│   │       ├── {% if 'visualization' in structure %}visualization{% endif %}/
│   │       ├── {% if 'features' in structure %}features{% endif %}/
│   │       └── {% if 'models' in structure %}models{% endif %}/
│   ├── tests/
│   │   ├── {% if 'bats' in tooling %}bats{% endif %}/
│   │   │   └── justfile.bats.jinja
│   ├── justfile.jinja
│   ├── .pre-commit-config.yaml.jinja
│   ├── pyproject.toml.jinja
│   ├── .python-version.jinja
│   ├── .gitignore.jinja
│   └── .gitattributes
├── copier.yml                                    # Template questions and defaults
├── justfile                                      # This repo's own dev recipes
├── ctt.toml                                      # copier-template-tester scenarios, renders into .ctt/, gitignored
├── cliff.toml                                    # This repo's own changelog config
├── release-please-config.json
├── .release-please-manifest.json
├── renovate.json                                 # This repo's own Renovate config
├── .yamllint.yml
├── pyproject.toml                                # This repo's own dev tooling
├── .python-version
├── uv.lock
├── LICENSE
└── README.md
```

### File Descriptions

* **`.github/`**
  * **`ISSUE_TEMPLATE/`**: Issue templates for bug reports, documentation updates, feature proposals, and technical-debt resolution.
  * **`workflows/lint.yml`**: Lints this repository's own files. Runs `rumdl` for markdown, `yamllint` for YAML, and `j2lint` for the Jinja templates under `template/`.
  * **`workflows/test-template.yml`**: Renders every `ctt.toml` variant, then runs `ruff format --check`, `ruff check`, and `pytest` against each rendered output, plus `just test-bats` in variants with `bats`.
  * **`workflows/semgrep.yml`**: Runs `semgrep ci` on pushes, PRs, and manual runs with the `SEMGREP_APP_TOKEN` secret.
  * **`workflows/release.yml`**: Lints each PR commit against Conventional Commits. On push, `release-please` opens or updates a release PR, and `git-cliff` commits this repo's own `CHANGELOG.md` onto that PR's branch.
* **`template/`**: The Copier source tree. A path wrapped in `{% if %}`/`{% endif %}` is included when its condition holds, and `{{ variable }}` names are filled in, both from the answers in [Template Options](#template-options).
  * **`{{ _copier_conf.answers_file }}.jinja`**: Renders `.copier-answers.yml` into the generated project, recording the answers used for later `copier update` runs.
  * **`.github/ISSUE_TEMPLATE/`**: Copied into the generated project as-is.
  * **`.github/{% if 'github_actions' in tooling %}workflows{% endif %}/`**: Only included when `tooling` has `github_actions`. `lint.yml` runs ruff; `tests.yml.jinja` runs pytest with coverage, plus `just test-bats` with `bats`. `release.yml` (with `releases`) runs commit lint plus release-please, with git-cliff committing `CHANGELOG.md` onto the release PR. `semgrep.yml` (with `semgrep`) runs `semgrep ci` on pushes, PRs, and manual runs with the `SEMGREP_APP_TOKEN` secret. `publish.yml` (with `pypi`) publishes to PyPI on release. `image.yml` (with `image`) builds `Containerfile` and pushes it to ghcr.io on release.
  * **`tests/{% if 'bats' in tooling %}bats{% endif %}/`**: Tests for the `justfile` recipes, only included when `tooling` has `bats`.
  * **`{% if 'image' in tooling %}Containerfile{% endif %}.jinja`**: Installs the package and its locked dependencies into `/app/.venv` on a `python:<python_version>-slim` base, removes pip, and runs as UID 1000. Renovate bumps its base images.
  * **`{% if 'releases' in tooling %}cliff.toml{% endif %}`**, **`{% if 'releases' in tooling %}release-please-config.json{% endif %}.jinja`**, **`{% if 'releases' in tooling %}.release-please-manifest.json{% endif %}`**: Changelog and release-please config for the generated project, only included when `tooling` has `releases`. Uses `release-type: python`, which bumps `__version__` in the module's `__init__.py`.
  * **`{% if 'renovate' in tooling %}renovate.json{% endif %}`**: Renovate config for the generated project, only included when `tooling` has `renovate`. Enables the `pre-commit` manager (off by default in Renovate), monthly lock-file maintenance, and semantic `build(deps)` commits. Turns off the `copier` manager, so template updates come only from running `copier update`. Renovate also skips what the template owns: the base dependencies (`ipykernel`, `nbwipers`, `prek`, `pytest`, `pytest-cov`, and `ruff`), the template's pre-commit hooks, and the template's workflows. Update those in this template and propagate them with Copier. Renovate groups eligible updates, including majors and digests, into one weekly tooling PR and includes an update table in the commit body.
  * **`{% if 'notebooks' in structure %}notebooks{% endif %}/`**: Starter notebooks for data processing and analysis.
  * **`{% if 'reports' in structure %}reports{% endif %}/`**: Write-up, cleaning log, and a `figures/` folder.
  * **`README.md.jinja`**: The generated project's own README. Its directory tree lists only the selected `structure` folders, and selecting `features` or `models` switches it to data-science wording.
  * **`src/{{module_name}}/`**: The installable package, always generated, holding the selected `data/`, `visualization/`, `features/`, and `models/` subpackages.
  * **`data/.gitignore`**: Ignores everything in the generated project's `data/` folder except `.gitignore` and `README.md`.
  * **`tests/`**: `pytest` fixtures and an example test, always included.
  * **`pyproject.toml.jinja`** sets `exclude-newer = "7 days"` under `[tool.uv]`, a supply-chain cooldown; the generated `renovate.json` matches it with `minimumReleaseAge`.
  * **`justfile.jinja`**, **`.pre-commit-config.yaml.jinja`**, **`pyproject.toml.jinja`**, **`.python-version.jinja`**, **`.gitignore.jinja`**, **`.gitattributes`**: Generated project's root-level tooling config.
* **`copier.yml`**: The questions and defaults documented in [Template Options](#template-options).
* **`justfile`**: Recipes for this repository's own dev tooling. See [Development](#development).
* **`ctt.toml`**: [copier-template-tester](https://github.com/KyleKing/copier-template-tester) scenarios: `ci` (every `tooling` option), `no-ci` (no `tooling`), `no-notebooks` (with `bats`), `data-science` (every `structure` option, PyPI publishing with only the tooling it requires), and `minimal` (nothing selected). Rendered into `.ctt/` by `uv run ctt`.
* **`cliff.toml`**, **`release-please-config.json`**, **`.release-please-manifest.json`**: This repository's own git-cliff and release-please configuration. Uses `release-type: simple`, with `toml` `extra-files` entries for `pyproject.toml`'s `version` and this repository's `uv.lock` entry. `build(deps)` commits cut patch releases. Commits that only touch `.github/` do not cut a release.
* **`renovate.json`**: This repository's Renovate config. Sends every update, for the template and this repository's tooling, as one weekly `build(deps)` PR, with monthly lock-file maintenance. Turns off the `copier` manager.
* **`.yamllint.yml`**: `yamllint` config for this repository's own YAML.
* **`pyproject.toml`**, **`.python-version`**, **`uv.lock`**: This repository's own dev-tooling environment: `copier`, `copier-template-tester`, `rumdl`, `yamllint`, and `j2lint`. See [Development](#development).
