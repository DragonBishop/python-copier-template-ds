# Python Copier Template for Data Science

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Copier](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-orange.json)](https://github.com/copier-org/copier)

This is a [Copier](https://github.com/copier-org/copier) template for Python data analysis and data science projects. A generated project uses `uv` for packages and `just`, `mise`, or both for commands, and installs its code from `src/` as a package. Notebooks, reports, and extra subpackages are opt-in. Data files go in `data/`, which git ignores except for its `.gitignore` and `README.md`.

A generated project can also include:

* Lint and test workflows on GitHub Actions
* Releases with release-please and a git-cliff changelog
* Weekly dependency PRs from Renovate
* Semgrep scanning
* PyPI publishing and a container image on ghcr.io
* bats tests for the `just` and `mise` commands
* Markdown linting with rumdl

The template keeps generated projects current. It owns their tooling config, workflows, and base dev dependencies, and each template release reaches existing projects through `copier update`. Every release has an entry in [`CHANGELOG.md`](CHANGELOG.md).

The template is a fork of [Felix G. Williams's template](https://github.com/felixgwilliams/python-copier-template-ds/tree/main). It borrows the report and notebook scaffolding of Cookiecutter Data Science and replaces its `pip`/`make` workflow with `uv` and `just` or `mise`.

Create a project:

```shell
copier copy https://github.com/DragonBishop/python-copier-template-ds.git path/to/destination
```

Update a project to the latest template release:

```shell
copier update --trust --defaults
```

## Table of Contents

* [Template Options](#template-options)
* [Features](#features)
  * [Project Structure](#project-structure)
  * [just and mise](#just-and-mise)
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
| `task_runner` | multi-select | `just` | `just` adds a `justfile`; `mise` adds `mise.toml` and `mise.lock`. Choose at least one. |
| `tooling` | multi-select | `github_actions`, `releases`, `rumdl`, `renovate` | `github_actions`: lint/test workflows. `releases`: release-please + git-cliff, plus commit lint ([Commits and PRs](#commits-and-prs)). `rumdl`: markdown linting. `renovate`: weekly dependency PRs ([Renovate app](https://github.com/apps/renovate) required; Python patches only). `semgrep`: Semgrep scan on pushes, PRs, and manual runs with your Semgrep AppSec Platform policies (`SEMGREP_APP_TOKEN` secret required). `pypi`: publishes to PyPI when a release is published. `image`: adds a `Containerfile` and pushes its image to ghcr.io when a release is published. `cluster` adds ETL and ML publishing (requires `mise`). `bats`: adds `tests/bats/just.bats`, `tests/bats/mise.bats`, or both, to match `task_runner`, and a `test-bats` command ([bats](#bats)). `releases` and `semgrep` need `github_actions`; `pypi` and `image` need `releases`. |

`Containerfile`, `notebooks/`, `reports/`, `src/`, and `tests/` are one-time scaffolding: `copier update` won't re-create or overwrite them once they exist.

---

## Features

### Project structure

Most work happens in Jupyter notebooks.
`src/` holds an installable package with the functions and scripts shared across notebooks.
Unit tests use [Pytest](https://docs.pytest.org/en/stable/).

### just and mise

[just](https://github.com/casey/just) and [mise](https://github.com/jdx/mise) run project-specific commands. `mise` can also install and pin command-line tools, listed under `[tools]` in `mise.toml`. `task_runner` chooses one or both.

| `just` | `mise` | Use it to |
| --- | --- | --- |
| `just setup` | `mise setup` | Run all the setup commands listed below. |
| `just install` | `mise run packages` | Install the packages. |
| `just update` | `mise update` | Upgrade Python packages and refresh the selected runners’ lockfiles. |
| `just test-cov` | `mise test-cov` | Run the tests and write coverage reports. |
| `just test-bats` | `mise test-bats` | Run the [bats](#bats) tests, with `bats` in `tooling`. |
| `just git-setup` | `mise git-setup` | Set up the pre-commit hooks and the notebook filter. |

Generated Mise projects pin uv and any selected just, bats and rumdl tools. Run `mise trust` and `mise install` in the project. Keep `mise.lock` under version control. The template includes Linux x64 checksums. Renovate uses its native Mise manager for tool updates.

After editing tool or Python dependencies, run `mise lock` or `uv lock` and stage the changed lockfile. Pre-commit hooks refresh the affected lockfile and CI checks both. Use `mise update` to upgrade Python dependencies and refresh both lockfiles.

To move an existing project from `just` to `mise`, change the answer during an update:

```shell
copier update --trust --defaults -d 'task_runner=["mise"]'
```

#### Publish to Data Science Cluster

Choose `mise` in `task_runner` and `cluster` in `tooling`. Set `CLUSTER` to the absolute path of a trusted [cluster checkout](https://github.com/DragonBishop/data_science_cluster/blob/main/docs/FLOWS.md). Use the updated flows and MLflow images for the seven-day uv cutoff and `src/` imports.

For an existing project, run `copier update --trust` and add `cluster` to your existing tooling choices. Keep your other selections.

Commit `pyproject.toml` and `uv.lock` and push your flow to a public GitHub branch on `origin`. From the project root, substitute your flow names and entrypoints below.

```bash
export CLUSTER=/path/to/data_science_cluster
mise cluster-check
mise publish-flow load-sales flows/load.py:load_sales --cron '0 6 * * *'
mise publish-ml train-sales flows/train.py:train --parameters '{"days": 7}'
```

Both publish tasks run `cluster-check` first. It checks local origin tracking refs and committed manifests, then uses the cluster installer to test the locked dependencies in a temporary Python 3.14 environment. It cannot verify remote visibility or run your flow. Publishing registers HEAD on `etl-kubernetes` or `ml-kubernetes`. Repeat `--cron` on every scheduled release. Omitting it clears the schedule.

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

With `bats` in `tooling`, `tests/bats/` runs the `just` or `mise` commands in a temporary copy of the project and checks the results. Install bats 1.5 or later, then run `just test-bats` or `mise test-bats`.

### [prek](https://github.com/j178/prek)

`prek` runs checks on your files before each commit. It's a Rust reimplementation of [pre-commit](https://github.com/pre-commit/pre-commit) and reads the same `.pre-commit-config.yaml` format. Set it up with

```shell
prek install --prepare-hooks
```

The configuration is stored in `.pre-commit-config.yaml`, and includes basic file hygiene and `ruff` check/format. When `tooling` includes `rumdl`, it also includes markdown linting with [rumdl](https://github.com/rvben/rumdl).

### Github Actions

Optional GitHub workflows: a `lint` job that runs `ruff check` and `ruff format --check` and a `tests` job that runs `pytest`, plus the bats tests with `bats` (`github_actions`); a `release` workflow that versions with [release-please](https://github.com/googleapis/release-please) and commits a [git-cliff](https://github.com/orhun/git-cliff) `CHANGELOG.md` onto each release PR (`releases`); a Semgrep scan (`semgrep`); and an `image` workflow that builds `Containerfile` and pushes `ghcr.io/<owner>/<repo>:<version>` on each published release (`image`). `.yaml` issue templates are included.

The `release` workflow authenticates release-please with a GitHub App: install a GitHub App with `Contents: Read and write` and `Pull requests: Read and write` permissions on the generated repo, then set two repository secrets: `RELEASE_PLEASE_APP_CLIENT_ID` and `RELEASE_PLEASE_APP_PRIVATE_KEY`.

### Commits and PRs

A generated project's PRs must pass these checks:

* **`lint` and `tests`** (`github_actions`): ruff and pytest must pass, plus the bats tests with `bats`. With `releases`, `tests` is skipped on release-please PRs that only change version files and `CHANGELOG.md`.
* **Commit lint** (`releases`): every non-merge commit subject in the PR must be a [Conventional Commit](https://www.conventionalcommits.org/), `type(scope)!: description`, with `type` one of `feat`, `fix`, `docs`, `refactor`, `test`, `build`, `ci`, `chore`, or `revert`. release-please versions from the same messages: `feat` bumps the minor version, `fix` the patch, and `!` or a `BREAKING CHANGE:` footer the major. Renovate (`renovate`) writes semantic `build(deps)` commits, so its PRs pass. `build(deps)` commits appear in the changelog's Dependencies section, one line per updated package, and do not cut a release on their own.
* **Semgrep** (`semgrep`): any finding fails the PR.

Squash merges replace a PR's commits with one commit titled after the PR, which the lint never checks. If you squash, give PRs Conventional Commit titles, or turn off squash merging:

```shell
gh api -X PATCH repos/{owner}/{repo} -F allow_squash_merge=false
```

---

## Development

[mise](https://mise.jdx.dev) installs the tools and runs the commands for developing this template. With mise and [uv](https://github.com/astral-sh/uv) installed, run this once:

```shell
mise trust
mise install
```

`mise.toml` pins [just](https://github.com/casey/just), [bats](https://github.com/bats-core/bats-core), [git-cliff](https://github.com/orhun/git-cliff), and [rumdl](https://github.com/rvben/rumdl). The tasks run [Copier](https://github.com/copier-org/copier), [copier-template-tester](https://github.com/KyleKing/copier-template-tester) (`ctt`), [yamllint](https://github.com/adrienverge/yamllint), and [j2lint](https://github.com/aristanetworks/j2lint) through uv. Run `mise tasks` to list the tasks.

| Command | Use it to |
| --- | --- |
| `mise lint` | Lint this repository's markdown, YAML, and the Jinja templates under `template/`, in parallel. |
| `mise format` | Fix markdown formatting. |
| `mise check-renovate` | Validate this repository's `.github/renovate.json` and the one generated projects get. Needs Node.js 24.22.3 or later. |
| `mise changelog` | Preview the changelog entries the next release will get. |
| `mise render` | Render every `ctt.toml` variant into `.ctt/`. Stage new template files first, because `ctt` skips untracked files. |
| `mise test` | Render every variant, then run `ruff`, `pytest`, and the bats tests against them in parallel. |
| `mise test-locks` | Check all eight combinations of pinned Mise tools. |
| `mise test-project <dir>` | Lint and test one generated project. |
| `mise test-update` | Check that a project generated at the latest release updates to the working tree and adds `mise` without conflicts. |
| `mise clean` | Delete the rendered variants. |
| `mise new <dest> [answers]` | Create a project from the working tree, e.g. `mise new ../demo -d project_name="Demo"`. |
| `mise update <project>` | Update a generated project to the latest template release. |

CI runs `mise lint` (`lint.yml`) and `mise test` and `mise test-update` (`test-template.yml`). `semgrep.yml` scans the repo on PRs, pushes to `main`, and manual runs.

---

## Repository Structure

```text
├── .github/
│   ├── ISSUE_TEMPLATE/                          # Bug/documentation/feature/tech-debt issue forms
│   ├── workflows/
│   │   ├── lint.yml                             # rumdl + yamllint + j2lint on this repo's own files
│   │   ├── test-template.yml                    # renders every ctt.toml variant, then ruff/pytest/bats against each
│   │   ├── semgrep.yml                          # Semgrep scan on pushes, PRs, and manual runs
│   │   └── release.yml                          # commit lint + release-please + git-cliff changelog
│   ├── cliff.toml                               # This repo's own changelog config
│   ├── release-please-config.json
│   ├── .release-please-manifest.json
│   └── renovate.json                            # This repo's own Renovate config
├── template/                                    # _subdirectory in copier.yml; everything Copier renders
│   ├── {{ _copier_conf.answers_file }}.jinja    # writes .copier-answers.yml into the generated project
│   ├── .github/
│   │   ├── ISSUE_TEMPLATE/                      # copied as-is into generated projects
│   │   ├── {% if 'github_actions' in tooling %}workflows{% endif %}/
│   │   │   ├── lint.yml
│   │   │   ├── tests.yml.jinja
│   │   │   ├── {% if 'releases' in tooling %}release.yml{% endif %}
│   │   │   ├── {% if 'semgrep' in tooling %}semgrep.yml{% endif %}
│   │   │   ├── {% if 'pypi' in tooling %}publish.yml{% endif %}
│   │   │   └── {% if 'image' in tooling %}image.yml{% endif %}
│   │   ├── {% if 'releases' in tooling %}cliff.toml{% endif %}
│   │   ├── {% if 'releases' in tooling %}release-please-config.json{% endif %}.jinja
│   │   ├── {% if 'releases' in tooling %}.release-please-manifest.json{% endif %}
│   │   └── {% if 'renovate' in tooling %}renovate.json{% endif %}
│   ├── {% if 'image' in tooling %}Containerfile{% endif %}.jinja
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
│   │   │   └── {% yield runner from task_runner %}{{ runner }}{% endyield %}.bats.jinja
│   ├── {% if 'just' in task_runner %}justfile{% endif %}.jinja
│   ├── {% if 'mise' in task_runner %}mise.lock{% endif %}.jinja
│   ├── {% if 'mise' in task_runner %}mise.toml{% endif %}.jinja
│   ├── .pre-commit-config.yaml.jinja
│   ├── pyproject.toml.jinja
│   ├── .python-version.jinja
│   ├── .gitignore.jinja
│   └── .gitattributes
├── copier.yml                                    # Template questions and defaults
├── mise.toml                                     # This repo's own tools and dev tasks
├── mise.lock
├── ctt.toml                                      # copier-template-tester scenarios, renders into .ctt/, gitignored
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
  * **`workflows/test-template.yml`**: Renders every `ctt.toml` variant, then runs `ruff format --check`, `ruff check`, and `pytest` against each rendered output, plus the bats tests in variants with `bats`.
  * **`workflows/semgrep.yml`**: Runs `semgrep ci` on pushes, PRs, and manual runs with the `SEMGREP_APP_TOKEN` secret.
  * **`workflows/release.yml`**: Lints each PR commit against Conventional Commits. On push, `release-please` opens or updates a release PR, and a second commit on that PR's branch updates `CHANGELOG.md` with `git-cliff` and the version in `pyproject.toml` and `uv.lock`.
* **`template/`**: The Copier source tree. A path wrapped in `{% if %}`/`{% endif %}` is included when its condition holds, and `{{ variable }}` names are filled in, both from the answers in [Template Options](#template-options).
  * **`{{ _copier_conf.answers_file }}.jinja`**: Renders `.copier-answers.yml` into the generated project, recording the answers used for later `copier update` runs.
  * **`.github/ISSUE_TEMPLATE/`**: Copied into the generated project as-is.
  * **`.github/{% if 'github_actions' in tooling %}workflows{% endif %}/`**: Only included when `tooling` has `github_actions`. `lint.yml` runs ruff; `tests.yml.jinja` runs pytest with coverage, plus the bats tests with `bats`. `release.yml` (with `releases`) runs commit lint plus release-please, with git-cliff committing `CHANGELOG.md` onto the release PR. `semgrep.yml` (with `semgrep`) runs `semgrep ci` on pushes, PRs, and manual runs with the `SEMGREP_APP_TOKEN` secret. `publish.yml` (with `pypi`) publishes to PyPI on release. `image.yml` (with `image`) builds `Containerfile` and pushes it to ghcr.io on release.
  * **`tests/{% if 'bats' in tooling %}bats{% endif %}/`**: Tests for the `just` and `mise` commands, one file per `task_runner` choice, only included when `tooling` has `bats`.
  * **`{% if 'image' in tooling %}Containerfile{% endif %}.jinja`**: Installs the package and its locked dependencies into `/app/.venv` on a `python:<python_version>-slim` base, removes pip, and runs as UID 1000. Renovate bumps its base images.
  * **`.github/{% if 'releases' in tooling %}cliff.toml{% endif %}`**, **`.github/{% if 'releases' in tooling %}release-please-config.json{% endif %}.jinja`**, **`.github/{% if 'releases' in tooling %}.release-please-manifest.json{% endif %}`**: Changelog and release-please config for the generated project, only included when `tooling` has `releases`. Uses `release-type: python`, which bumps `__version__` in the module's `__init__.py`.
  * **`.github/{% if 'renovate' in tooling %}renovate.json{% endif %}`**: Renovate config for the generated project, only included when `tooling` has `renovate`. Enables the `pre-commit` manager (off by default in Renovate), monthly lock-file maintenance, and semantic `build(deps)` commits. Turns off the `copier` manager, so template updates come only from running `copier update`. Renovate also skips what the template owns: the base dependencies (`ipykernel`, `nbwipers`, `prek`, `pytest`, `pytest-cov`, and `ruff`), the template's pre-commit hooks, and the template's workflows. Update those in this template and propagate them with Copier. Renovate groups eligible updates, including majors and digests, into one weekly tooling PR and includes an update table in the commit body.
  * **`{% if 'notebooks' in structure %}notebooks{% endif %}/`**: Starter notebooks for data processing and analysis.
  * **`{% if 'reports' in structure %}reports{% endif %}/`**: Write-up, cleaning log, and a `figures/` folder.
  * **`README.md.jinja`**: The generated project's own README. Its directory tree lists only the selected `structure` folders, and selecting `features` or `models` switches it to data-science wording.
  * **`src/{{module_name}}/`**: The installable package, always generated, holding the selected `data/`, `visualization/`, `features/`, and `models/` subpackages.
  * **`data/.gitignore`**: Ignores everything in the generated project's `data/` folder except `.gitignore` and `README.md`.
  * **`tests/`**: `pytest` fixtures and an example test, always included.
  * **`pyproject.toml.jinja`** sets `exclude-newer = "7 days"` under `[tool.uv]`, a supply-chain cooldown; the generated `renovate.json` matches it with `minimumReleaseAge`.
  * **`{% if 'just' in task_runner %}justfile{% endif %}.jinja`**, **`{% if 'mise' in task_runner %}mise.toml{% endif %}.jinja`**: Project commands for each selected runner. Mise also gets a matching `mise.lock` and optional cluster tasks.
  * **`.pre-commit-config.yaml.jinja`**, **`pyproject.toml.jinja`**, **`.python-version.jinja`**, **`.gitignore.jinja`**, **`.gitattributes`**: Generated project's root-level tooling config.
* **`copier.yml`**: The questions and defaults documented in [Template Options](#template-options).
* **`mise.toml`**, **`mise.lock`**: The pinned tools and the tasks for developing this repository. See [Development](#development).
* **`ctt.toml`**: [copier-template-tester](https://github.com/KyleKing/copier-template-tester) scenarios: `ci` (every `tooling` option, with `just` and `mise`), `mise` (`mise` alone, with `bats`), `no-ci` (no `tooling`), `no-notebooks` (with `bats`), `data-science` (every `structure` option, PyPI publishing with only the tooling it requires), and `minimal` (nothing selected). Rendered into `.ctt/` by `mise render`.
* **`.github/cliff.toml`**, **`.github/release-please-config.json`**, **`.github/.release-please-manifest.json`**: This repository's own git-cliff and release-please configuration. Uses `release-type: simple`, with `toml` `extra-files` entries for `pyproject.toml`'s `version` and this repository's `uv.lock` entry. `build(deps)` commits cut patch releases. Commits that only touch `.github/` do not cut a release.
* **`.github/renovate.json`**: This repository's Renovate config. Sends every update, for the template and this repository's tooling, as one weekly `build(deps)` PR, with monthly lock-file maintenance. Turns off the `copier` manager.
* **`.yamllint.yml`**: `yamllint` config for this repository's own YAML.
* **`pyproject.toml`**, **`.python-version`**, **`uv.lock`**: This repository's own dev-tooling environment: `copier`, `copier-template-tester`, `yamllint`, and `j2lint`. See [Development](#development).
