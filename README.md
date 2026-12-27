# Python Copier Template for Data Science

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Copier](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-orange.json)](https://github.com/copier-org/copier)

Create a Python package with uv, just or mise, and optional notebooks and reports. Use the [standalone templates](#standalone-templates) to add infrastructure, CI or tooling to an existing repository.

## Quick start

Install Copier, uv and your chosen runner. Review the template before using `--trust`, which allows Copier to run setup and migrations.

```shell
copier copy --trust https://github.com/DragonBishop/python-copier-template-ds.git path/to/destination
```

Commit `.copier-answers.yml` with the project.

## Updating a project

From a clean checkout of the generated project, run `copier update --trust --defaults`. Review the diff and the [release notes](CHANGELOG.md).

Copier leaves `README.md`, `data/`, `notebooks/`, `reports/`, `src/` and `tests/` at the project root untouched. It merges changes to other template files, including the release manifest. Starting with v3, Copier also merges changes to an existing `Containerfile`.

To keep custom CI workflows while updating everything else, pass the paths on each update.

```shell
copier update --trust --defaults \
  --skip .github/workflows/lint.yml \
  --skip .github/workflows/tests.yml
```

`--skip` preserves an existing file. Use `--exclude` to keep a path absent as well. Review `git status` and `git diff --check` for conflicts before committing.

Run `uv lock` if dependencies changed.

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
| [GitHub Actions](templates/ci-cd/github-actions/) | Selected workflows and optional release configuration under `.github/` | `.copier-github-actions.yml` |
| [Containers](templates/ci-cd/containers/) | `Containerfile`, seeded once | `.copier-containers.yml` |

Ansible, OpenTofu, Tekton and container templates fill in missing files. Recopy can restore deleted examples. Use `--skip` to protect custom workflows and runners. Review `mise.toml` and `mise.lock` together.

### Workflow selection

The default `infrastructure` workflow checks Ansible playbook syntax and runs OpenTofu formatting, validation and plan tests for each `infra/*/plan/`. It skips tools whose files are absent.

For Tekton YAML linting alone, select `tekton`. The workflow never applies manifests or starts a pipeline.

```sh
copier copy "$PWD/templates/ci-cd/tekton" ../pipelines
copier copy -d 'workflows=["tekton"]' "$PWD/templates/ci-cd/github-actions" ../pipelines
```

### Ansible releases

Run `ansible-playbook <namespace>.<collection>.site` from the project root. Copier keeps an existing `ansible.cfg`. If you have one, add `ansible` to `collections_path` under `[defaults]`.

Python projects with `releases` enabled already have the release workflow. For a standalone collection, select `releases` in the GitHub Actions template and [configure the GitHub App](#github-actions).

```sh
copier copy -d 'workflows=["infrastructure","releases"]' "$PWD/templates/ci-cd/github-actions" ../demo
```

On a release PR, release-please updates each collection’s `galaxy.yml` to the repository version. Git-cliff writes `CHANGELOG.md` at the root and beside each `galaxy.yml`. Each collection log covers its own directory and the shared `ansible.cfg`.

The standalone template preserves existing release files. If you maintain a custom release workflow, merge the collection changes into it manually.

### Refreshing a standalone template

Copier saves the source path in the answers file. Keep the checkout at that path. Commit local edits first because `recopy` can overwrite them without merging.

Preview from the destination project, then omit `--pretend` to apply.

```sh
copier recopy --answers-file .copier-ansible.yml --defaults --pretend
```

If you used a relative source path, run the command from the original directory and pass the destination as the last argument.

## Template options

| Question | Default | Details |
| --- | --- | --- |
| `project_name` | Required | Letters and digits separated by single spaces. The title keeps your capitalization. |
| `module_name` | Lowercase project name with underscores | Copier prompts if the derived name starts with a digit. |
| `structure` | `data`, `visualization`, `notebooks`, `reports` | Choose package directories (`data`, `visualization`, `features`, `models`), notebooks and reports. |
| `python_version` | `3.14.7` | Sets `.python-version` and the minimum Python version in `pyproject.toml`. |
| `task_runner` | `just` | Select just, mise or both. |
| `tooling` | `github_actions`, `releases`, `rumdl`, `renovate` | See [Tooling](#tooling). |

### Tooling

| Option | Adds | Requires |
| --- | --- | --- |
| `github_actions` | Lint and test workflows | GitHub Actions |
| `releases` | release-please, git-cliff and [commit checks](#commits-and-prs) | `github_actions` and a [GitHub App](#github-actions) |
| `rumdl` | Markdown linting | — |
| `renovate` | Weekly dependency PRs and monthly lockfile maintenance | [Renovate app](https://github.com/apps/renovate) |
| `semgrep` | Scans on pushes, PRs and manual runs | `github_actions` and a `SEMGREP_APP_TOKEN` secret |
| `pypi` | Package publication on release | `releases` |
| `image` | Containerfile and image publication to ghcr.io on release | `releases` |
| `cluster` | [ETL and ML publishing](https://github.com/DragonBishop/data_science_cluster/blob/main/docs/FLOWS.md) | `mise` |
| `bats` | Runner tests | [Bats](https://github.com/bats-core/bats-core) 1.5+ |

## Generated projects

### just and mise

For mise projects, run `mise trust` and `mise install` before setup. Commit `mise.lock` alongside `uv.lock`.

| `just` | `mise` | Use it to |
| --- | --- | --- |
| `just setup` | `mise setup` | Install dependencies and configure Git hooks and filters. |
| `just install` | `mise run packages` | Install the packages. |
| `just update` | `mise update` | Upgrade Python packages and refresh the selected runners’ lockfiles. |
| `just git-setup` | `mise git-setup` | Set up the pre-commit hooks and the notebook filter. |

Switch an existing project to mise with `copier update --trust --defaults -d 'task_runner=["mise"]'`.

### Local checks

Setup installs [prek](https://github.com/j178/prek) hooks for file hygiene, Ruff and lockfile updates. With notebooks enabled, [nbwipers](https://github.com/felixgwilliams/nbwipers) strips outputs on commit. Optional Markdown checks skip `CHANGELOG.md`, `license.md`, `LICENSE.md` and `reports/REPORT.md`.

### GitHub Actions

`lint.yml` runs Ruff and optional rumdl. `tests.yml` checks lockfiles and runs pytest and optional Bats tests. Neither workflow invokes prek.

For `releases`, install a GitHub App on the generated repository with read and write access to Contents and Pull requests. Set the repository secrets `RELEASE_PLEASE_APP_CLIENT_ID` and `RELEASE_PLEASE_APP_PRIVATE_KEY`. The workflow uses [release-please](https://github.com/googleapis/release-please) for versioning and [git-cliff](https://github.com/orhun/git-cliff) to update `CHANGELOG.md` on release PRs.

### Commits and PRs

When releases are enabled, use [Conventional Commits](https://www.conventionalcommits.org/) for non-merge commits. Allowed types are `feat`, `fix`, `docs`, `refactor`, `test`, `build`, `ci`, `chore` and `revert`. Mark incompatible changes with `!` or a `BREAKING CHANGE:` footer.

## Development

[copier.yml](copier.yml) defines the project questions and renders [templates/data-science/](templates/data-science/). The root and standalone templates share the [runner question](templates/tooling/runners.yml).

Give each standalone template its own answers file. Add its paths to the [ownership table](#file-ownership) and cover them in the [composition tests](tests/integration/test_composition.py).

[CI](.github/workflows/test-template.yml) runs unit, integration and system tests. The [ctt scenarios](ctt.toml) define the generated projects. The [lint workflow](.github/workflows/lint.yml) checks the template sources and a rendered Ansible collection.

This project is a fork of [Felix G. Williams's template](https://github.com/felixgwilliams/python-copier-template-ds/tree/main). The notebook and report layout draws on Cookiecutter Data Science.
