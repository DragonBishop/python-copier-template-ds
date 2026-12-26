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

---

## Standalone templates

Run the commands you need from a local checkout of this repository. Use the root template to update runners it already manages.

```sh
copier copy -d 'task_runner=["just","mise"]' "$PWD/templates/tooling" ../demo
copier copy "$PWD/templates/infrastructure/ansible" ../demo
copier copy "$PWD/templates/infrastructure/opentofu" ../demo
copier copy "$PWD/templates/ci-cd/tekton" ../demo
copier copy -d 'workflows=["infrastructure","tekton"]' "$PWD/templates/ci-cd/github-actions" ../demo
```

For a Python image, run `copier copy "$PWD/templates/ci-cd/containers" ../app`. The build expects `README.md`, `pyproject.toml`, `uv.lock` and `src/` in the build context.

### File ownership

| Template | Writes | Answers |
| --- | --- | --- |
| [tooling](templates/tooling/) | Selected justfile, mise tool pins and lock | `.copier-tooling.yml` |
| [Ansible](templates/infrastructure/ansible/) | Collection under `ansible/` and a root `ansible.cfg` | `.copier-ansible.yml` |
| [OpenTofu](templates/infrastructure/opentofu/) | Plan, test and ignore rules under `infra/` | `.copier-opentofu.yml` |
| [Tekton](templates/ci-cd/tekton/) | Starter manifests in `tekton/tasks/` and `tekton/pipelines/` | `.copier-tekton.yml` |
| [GitHub Actions](templates/ci-cd/github-actions/) | Selected workflows under `.github/workflows/` | `.copier-github-actions.yml` |
| [Containers](templates/ci-cd/containers/) | `Containerfile`, seeded once | `.copier-containers.yml` |

Ansible, OpenTofu, Tekton and container templates fill in missing files. Recopy can restore deleted examples. Use `--skip` to protect custom workflows and runners. Review `mise.toml` and `mise.lock` together.

### Workflow selection

The default `infrastructure` workflow checks Ansible playbook syntax and runs OpenTofu formatting, validation and plan tests for each `infra/*/plan/`. It skips tools whose files are absent.

For Tekton YAML linting alone, select `tekton`. The workflow never applies manifests or starts a pipeline.

```sh
copier copy "$PWD/templates/ci-cd/tekton" ../pipelines
copier copy -d 'workflows=["tekton"]' "$PWD/templates/ci-cd/github-actions" ../pipelines
```

### Refreshing a standalone template

Copier saves the source path in the answers file. Keep the checkout at that path. Commit local edits first because `recopy` can overwrite them without merging.

Preview from the destination project, then omit `--pretend` to apply.

```sh
copier recopy --answers-file .copier-ansible.yml --defaults --pretend
```

If you used a relative source path, run the command from the original directory and pass the destination as the last argument.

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

| To change | Start here |
| --- | --- |
| Root questions, setup and migrations | [copier.yml](copier.yml) and its YAML includes |
| Generated project layout | [template/](template/), including conditional paths and Jinja includes |
| Runner commands, tool pins and Python dependencies | [templates/tooling/](templates/tooling/) |
| Ansible and OpenTofu checks | [templates/infrastructure/](templates/infrastructure/) |
| Workflows, pipelines and container builds | [templates/ci-cd/](templates/ci-cd/) and [template/.github/](template/.github/) |
| Render scenarios and tests | [ctt.toml](ctt.toml) and [tests/](tests/) |
| Repository automation | [.github/workflows/](.github/workflows/) and [.github/renovate.json](.github/renovate.json) |

The root template includes shared sources from `templates/`. Follow the include before editing a generated file. Keep the [standalone ownership table](#file-ownership) in sync when adding paths.

Renovate leaves Copier updates to the project maintainer. For generated projects, update base dependencies, pre-commit hooks and managed workflows in the template, then distribute them through a template release. Renovate handles other eligible dependencies and limits Python updates to patches.

This project is a fork of [Felix G. Williams's template](https://github.com/felixgwilliams/python-copier-template-ds/tree/main). The notebook and report layout draws on Cookiecutter Data Science.
