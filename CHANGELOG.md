## [3.0.1](https://github.com/DragonBishop/python-copier-template-ds/compare/v3.0.0...v3.0.1) - 2027-01-01

### 📦 Dependencies

- *(deps)* Update dependencies ([f1cc6c7](https://github.com/DragonBishop/python-copier-template-ds/commit/f1cc6c7a2c63aa33cb6acab31e5949ff885dd00a))
  - `MishaKav/pytest-coverage-comment` v1.13.1 → v1.13.2
  - `actions/create-github-app-token` v3.4.0 → v3.5.0
  - `casey/just` 1.59.0 → 1.60.0
  - `astral-sh/ruff-pre-commit` v0.17.7 → v0.17.8
  - `busybox` 1.37.0 → 1.38.0
  - `googleapis/release-please-action` v5.0.3 → v5.0.4
  - `jdx/mise-action` v5.6.2 → v5.7.0
  - `opentofu/opentofu` v1.13.11 → v1.13.13
  - `prek` 0.6.1 → 0.6.2
  - `ruff` 0.17.7 → 0.17.8
  - `rvben/rumdl-pre-commit` v0.4.2 → v0.4.4
  - `semgrep/semgrep` 1.189.0 → 1.190.0

## [3.0.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.8.0...v3.0.0) - 2026-12-27

### 🚀 Features

- *(template)* Generate kebab-case filenames ([abe8734](https://github.com/DragonBishop/python-copier-template-ds/commit/abe8734a9010c5e83ae14d352ffbb306ca2de2a8))
- *(tooling)* Add standalone just and mise runners ([b48bf36](https://github.com/DragonBishop/python-copier-template-ds/commit/b48bf36bf15425be9c6915061329ab57cab0c993))
- *(infrastructure)* Add standalone Ansible and OpenTofu templates ([343a84a](https://github.com/DragonBishop/python-copier-template-ds/commit/343a84a809cd065eb603b4f3168c92258ccf6156))
- *(ci)* Add standalone Actions, container and Tekton templates ([2cf3498](https://github.com/DragonBishop/python-copier-template-ds/commit/2cf3498e697587fb12c566ff3d82685b4800ac40))
- *(releases)* Share release automation and publish Ansible changelogs ([2a7105c](https://github.com/DragonBishop/python-copier-template-ds/commit/2a7105c3fe99beeebf7264e7c511ad8580ce73f0))
- *(ansible)* Exercise collection playbooks with Molecule in CI ([a31fbce](https://github.com/DragonBishop/python-copier-template-ds/commit/a31fbce2fe5e08c9d99579998aa2dc9412f690b6))

### 📚 Documentation

- Map template sources, file ownership and refresh workflows ([0664d6a](https://github.com/DragonBishop/python-copier-template-ds/commit/0664d6a45076f0376c23cbe5f9fd73d1db957a69))
- Update project options and testing instructions ([fa9cc0a](https://github.com/DragonBishop/python-copier-template-ds/commit/fa9cc0a21a593f7775acae3a81ccbc5dc4d7c39b))
- *(template)* Move MIT terms to LICENSE and drop the cluster walkthrough ([9352477](https://github.com/DragonBishop/python-copier-template-ds/commit/935247760251240dfa8c3015f519b03759c2cc2c))

### ♻️ Refactor

- *(tooling)* Share Python settings and runner questions ([05b423c](https://github.com/DragonBishop/python-copier-template-ds/commit/05b423c4582e5b308d7fa36ee4e0e6b8b2b65cbf))
- *(tooling)* Share just recipes, mise tasks and tool locks ([65ba7bf](https://github.com/DragonBishop/python-copier-template-ds/commit/65ba7bf9b23e558258981b90cf408e6aade4c33c))
- *(ci)* Share workflow and container sources ([c25e07d](https://github.com/DragonBishop/python-copier-template-ds/commit/c25e07d4ba75929060f43a56b7bf8e85bb7b57dc))
- *(template)* Clarify project setup and validate rendered Renovate config ([51ca259](https://github.com/DragonBishop/python-copier-template-ds/commit/51ca25934561e776b1a8cad5ccbe7571f8fd03d4))
- *(templates)* Consolidate project and standalone sources under templates ([ecc05eb](https://github.com/DragonBishop/python-copier-template-ds/commit/ecc05eb0f8bcb06ff3aa0f7e4fa6958b11485dad))
- *(template)* Separate lint, test and local hook checks ([c02047c](https://github.com/DragonBishop/python-copier-template-ds/commit/c02047c7744a6588f910e3a010a58f8828daef3a))

### 🧪 Testing

- Set up pytest fixtures and verify generated package versions ([62911f3](https://github.com/DragonBishop/python-copier-template-ds/commit/62911f37773900a59bf54efecc76b0df06d77720))
- Cover question defaults, ctt scenarios and tool locks ([38c2020](https://github.com/DragonBishop/python-copier-template-ds/commit/38c2020711de5d6dc6fb403520c0989e5bb10261))
- *(integration)* Verify standalone ownership and recopy previews ([e8ced92](https://github.com/DragonBishop/python-copier-template-ds/commit/e8ced92186fb2d6d06c6a1815e85a969cb5a71e9))
- *(integration)* Verify upgrades and preserve downstream edits ([0829797](https://github.com/DragonBishop/python-copier-template-ds/commit/08297974532ed8d07bbb7b191b7c79dd93ed3b6d))
- *(system)* Exercise generated projects, pipelines and containers ([448ce53](https://github.com/DragonBishop/python-copier-template-ds/commit/448ce53494017ef7c0dd9ff64175e8c1ce4daab6))

### ⚙️ Miscellaneous Tasks

- Run pytest suites independently in GitHub Actions ([64ea62a](https://github.com/DragonBishop/python-copier-template-ds/commit/64ea62a41b3d8a14d7c1cc05cda69fdad1d72d0d))
- Run linters directly and install independent local prek hooks ([1279ccd](https://github.com/DragonBishop/python-copier-template-ds/commit/1279ccda878b5c58a83d06fe84cecb35b61303f1))
- Release 3.0.0 ([6187819](https://github.com/DragonBishop/python-copier-template-ds/commit/61878194089de452a6a2fe50d68c2f694cf37bfb))

## [2.8.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.7.0...v2.8.0) - 2026-12-23

### 🚀 Features

- *(cluster)* Add Mise checks and publishing for ETL and ML flows ([7be869e](https://github.com/DragonBishop/python-copier-template-ds/commit/7be869ec94bd9d5988decf902410cc84f52e5365))

### 🐛 Bug Fixes

- *(mise)* Pin generated tools and keep both lockfiles in sync ([67a0099](https://github.com/DragonBishop/python-copier-template-ds/commit/67a0099b4177b539e278d2b3550d4e98f272e114))
- *(changelog)* List package version changes for lock file maintenance ([ebd518d](https://github.com/DragonBishop/python-copier-template-ds/commit/ebd518dddb4e3aaad7696959a3f84d3b2469dff7))

### 📦 Dependencies

- *(deps)* Update googleapis/release-please-action action to v5.0.3 ([a0fccd0](https://github.com/DragonBishop/python-copier-template-ds/commit/a0fccd03e3d9d5487db1a9058257594dc15bbb5e))
  - `googleapis/release-please-action` v5.0.2 → v5.0.3
- *(deps)* Lock file maintenance ([762de52](https://github.com/DragonBishop/python-copier-template-ds/commit/762de5295dfbd439654ea712e7b3b2f31684d59e))
  - `copier-template-tester` 3.0.0 → 3.0.1
  - `corallium` 2.4.0 → 2.4.1
  - `markdown-it-py` 4.3.0 → 4.4.0
  - `platformdirs` 4.14.10 → 4.15.1
  - `pyyaml` 6.0.4 → 6.0.5

## [2.7.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.6.1...v2.7.0) - 2026-12-18

### 🚀 Features

- *(template)* Choose just, mise or both as the task runner ([0a9102c](https://github.com/DragonBishop/python-copier-template-ds/commit/0a9102c3afd339084363f42ada21f8d204d50682))

### 🐛 Bug Fixes

- *(template)* Run a release PR's checks once ([fbf9b6b](https://github.com/DragonBishop/python-copier-template-ds/commit/fbf9b6b19deaf6ee1f9a58ec3cff57e6358bc660))

### ♻️ Refactor

- *(renovate)* Merge the rules for what the template owns ([5662ca0](https://github.com/DragonBishop/python-copier-template-ds/commit/5662ca053fb967cc1b8f9cf4a42a662bfcdc9798))

### 🧪 Testing

- *(template)* Test the mise tasks with bats ([d406300](https://github.com/DragonBishop/python-copier-template-ds/commit/d406300eb08e3940b965ddd0142d03693ccb2bf7))

### 📦 Dependencies

- *(deps)* Update dependencies ([4727f67](https://github.com/DragonBishop/python-copier-template-ds/commit/4727f67e9fdef7c9cabec75de80b396a90dd9baa))
  - `astral-sh/ruff-pre-commit` v0.17.6 → v0.17.7
  - `googleapis/release-please-action` v5.0.0 → v5.0.2
  - `prek` 0.6.0 → 0.6.1
  - `ruff` 0.17.6 → 0.17.7
  - `rvben/rumdl-pre-commit` v0.3.11 → v0.4.2
  - `semgrep/semgrep` 1.188.0 → 1.189.0
- *(deps)* Lock file maintenance ([fe701ae](https://github.com/DragonBishop/python-copier-template-ds/commit/fe701ae90b3afad019a689efb04762657156d182))
  - `platformdirs` 4.14.9 → 4.14.10
  - `wcwidth` 0.9.5 → 0.9.6

### ⚙️ Miscellaneous Tasks

- Develop the template with mise ([e2f5b59](https://github.com/DragonBishop/python-copier-template-ds/commit/e2f5b597e8227ef31dca9ff072f4789ead85ff26))
- *(release)* Run the git-cliff version that mise.toml pins ([18a94cf](https://github.com/DragonBishop/python-copier-template-ds/commit/18a94cf956c4041802c52cd8cfa0052664a7619d))

## [2.6.1](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.6.0...v2.6.1) - 2026-12-16

### ♻️ Refactor

- *(changelog)* Simplify cliff.toml ([dc565bf](https://github.com/DragonBishop/python-copier-template-ds/commit/dc565bfd417631bae3ad5942076f731d2439cd97))

### ⚙️ Miscellaneous Tasks

- *(template)* Keep the release and Renovate configs in .github ([1fb50b9](https://github.com/DragonBishop/python-copier-template-ds/commit/1fb50b9b092a11081c89860fe63e90b1bc3f32d3))

## [2.6.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.5.0...v2.6.0) - 2026-12-13

### 🚀 Features

- *(template)* Add a data folder that git ignores ([da01c60](https://github.com/DragonBishop/python-copier-template-ds/commit/da01c60c6bec5f14cc6d59de5797f757d4e31bc6))
- *(template)* Sync the gitignore with GitHub's Python, macOS and Linux templates ([1eda3c9](https://github.com/DragonBishop/python-copier-template-ds/commit/1eda3c9b0c7e7ae9b52f7335e6a79d6f540e814a))
- *(changelog)* List dependency updates per package under Dependencies ([c8745ff](https://github.com/DragonBishop/python-copier-template-ds/commit/c8745ff9f2fe35542c6fc9638cbd3eb4ca7abbff))
- *(renovate)* Leave template-owned workflows and hooks to copier update ([ab45454](https://github.com/DragonBishop/python-copier-template-ds/commit/ab45454a35a416c97ff1577643ecb8a5d3a119ba))
- Add a justfile for developing the template and run it in CI ([3ac9af6](https://github.com/DragonBishop/python-copier-template-ds/commit/3ac9af636fb1b85e09d2834b019859b56cbfb2ad))

### 🐛 Bug Fixes

- *(renovate)* Exclude Copier updates and group generated project tooling ([4822aa8](https://github.com/DragonBishop/python-copier-template-ds/commit/4822aa86626013c2a0c399c7c24297c04d59b525))
- *(template)* Move bats tests to tests/bats in existing projects ([70d98bb](https://github.com/DragonBishop/python-copier-template-ds/commit/70d98bbc31e6685077a9f518889f697616ecf156))

### 📚 Documentation

- Rewrite the README description ([da23785](https://github.com/DragonBishop/python-copier-template-ds/commit/da23785da2af2f7a8c557bc784a72c1d938c11d6))

### ♻️ Refactor

- *(bats)* Move generated justfile tests to tests/bats ([61beb26](https://github.com/DragonBishop/python-copier-template-ds/commit/61beb266a0230e4adbda7dd7e3f92dff445cac0d))
- *(copier)* Drop the v1 answer mapping ([c050d5f](https://github.com/DragonBishop/python-copier-template-ds/commit/c050d5f5a480e22ca6484280dd91eaedd4144b97))

### 📦 Dependencies

- *(deps)* Update template dependencies ([05a472f](https://github.com/DragonBishop/python-copier-template-ds/commit/05a472f821c191a2e55c50d953aadedf1aefe576))
  - `rvben/rumdl-pre-commit` v0.3.8 → v0.3.11
  - `prek` 0.5.12 → 0.6.0
- *(deps)* Lock file maintenance ([061b4ba](https://github.com/DragonBishop/python-copier-template-ds/commit/061b4ba2c7945cdcea6bafc9ed69f6b175bc6f78))
  - `dunamai` 1.26.3 → 1.26.5
  - `markdown-it-py` 4.2.0 → 4.3.0
  - `packaging` 26.3 → 26.4
  - `platformdirs` 4.13.5 → 4.14.9
  - `pydantic` 2.14.1 → 2.14.4
  - `pydantic-core` 2.50.1 → 2.50.5
  - `pyyaml` 6.0.3 → 6.0.4
  - `rumdl` 0.3.0 → 0.3.10
  - `typing-inspection` 0.4.4 → 0.4.5
  - `wcwidth` 0.9.4 → 0.9.5
- *(deps)* Update github actions ([1f40641](https://github.com/DragonBishop/python-copier-template-ds/commit/1f406418b7dbd2f4fcc3e9492f5bd3cbe795badb))
  - `astral-sh/setup-uv` v10.4.0@1db35dd → v10.4.2@36300ba
  - `semgrep/semgrep` 1.187.0 → 1.188.0

### ⚙️ Miscellaneous Tasks

- Release build(deps) commits and group all Renovate updates ([4c443bf](https://github.com/DragonBishop/python-copier-template-ds/commit/4c443bf3b62ddb9a0b7a27c07218d0d82df2bf35))

## [2.5.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.4.2...v2.5.0) - 2026-12-07

### 🚀 Features

- Add an option to test the justfile with bats ([4580b1e](https://github.com/DragonBishop/python-copier-template-ds/commit/4580b1e3c341327e1cc95d971af0b34a8b300dd7))

## [2.4.2](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.4.1...v2.4.2) - 2026-12-07

### 🐛 Bug Fixes

- Update renovate configuration to disable copier manager and manage base dependencies ([74a21d9](https://github.com/DragonBishop/python-copier-template-ds/commit/74a21d93c279bd75ae42fe69c0aee3f1af68efe9))

### 📦 Dependencies

- *(deps)* Update template dependencies ([9693c2c](https://github.com/DragonBishop/python-copier-template-ds/commit/9693c2cfd26223a5fc85a837d0d2f4b1e502c306))
  - `astral-sh/ruff-pre-commit` v0.17.5 → v0.17.6
  - `rvben/rumdl-pre-commit` v0.3.4 → v0.3.8
  - `prek` 0.5.11 → 0.5.12
  - `ruff` 0.17.5 → 0.17.6
- *(deps)* Update github actions ([0ea5209](https://github.com/DragonBishop/python-copier-template-ds/commit/0ea52097a7509330193f4db4069b365e85772fcd))
  - `astral-sh/setup-uv` v10.3.3@68559e9 → v10.4.0@1db35dd
  - `actions/create-github-app-token` v3.3.0@64ab729 → v3.4.0@f418cff
  - `semgrep/semgrep` 1.185.0 → 1.187.0

## [2.4.1](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.4.0...v2.4.1) - 2026-11-29

### 🐛 Bug Fixes

- Bump the minor version for breaking changes before 1.0.0 ([c4bb687](https://github.com/DragonBishop/python-copier-template-ds/commit/c4bb687f25453a92e38d0eaefc0c64aca102a06f))

## [2.4.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.3.1...v2.4.0) - 2026-11-29

### 🚀 Features

- Add an option to publish a container image ([dd73fb9](https://github.com/DragonBishop/python-copier-template-ds/commit/dd73fb933226dfd24766c59fdc3a56cc195dddd5))

### 🐛 Bug Fixes

- End changelogs with one newline and drop checkout credentials in publish.yml ([f9f3e9f](https://github.com/DragonBishop/python-copier-template-ds/commit/f9f3e9f0f6a4a16c2e21e0b7d70990a035bb5a95))

### 📦 Dependencies

- *(deps)* Update template dependencies ([7c6bb6e](https://github.com/DragonBishop/python-copier-template-ds/commit/7c6bb6e040d6d86a1ab9e87810982c645300ee61))
  - `astral-sh/ruff-pre-commit` v0.17.4 → v0.17.5
  - `rvben/rumdl-pre-commit` v0.3.2 → v0.3.4
  - `prek` 0.5.10 → 0.5.11
  - `ruff` 0.17.4 → 0.17.5
- *(deps)* Update github actions ([b8ccb0a](https://github.com/DragonBishop/python-copier-template-ds/commit/b8ccb0a6712a65c5127e7202fc7797d82d975824))
  - `semgrep/semgrep` 1.184.0 → 1.185.0
  - `MishaKav/pytest-coverage-comment` v1.13.0@9516bf7 → v1.13.1@4cfb48e

## [2.3.1](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.3.0...v2.3.1) - 2026-11-15

### 🐛 Bug Fixes

- Improve validation and help text for project_name and module_name in copier.yml ([9333d39](https://github.com/DragonBishop/python-copier-template-ds/commit/9333d3952ca2e410ec2434b14e59ec812dea91f3))

### 📦 Dependencies

- *(deps)* Update template dependencies ([14b3728](https://github.com/DragonBishop/python-copier-template-ds/commit/14b37282f6b220c74361401cf894a277063cf138))
  - `astral-sh/ruff-pre-commit` v0.17.2 → v0.17.4
  - `rvben/rumdl-pre-commit` v0.3.0 → v0.3.2
  - `pytest` 9.1.1 → 9.2.0
  - `prek` 0.5.7 → 0.5.10
  - `ruff` 0.17.2 → 0.17.4
- *(deps)* Update github actions ([f597b9d](https://github.com/DragonBishop/python-copier-template-ds/commit/f597b9df27fbb42e8d8d7b3c7916933570d994dc))
  - `astral-sh/setup-uv` v10.3.2@07a047e → v10.3.3@68559e9
  - `semgrep/semgrep` 1.182.1 → 1.184.0
  - `MishaKav/pytest-coverage-comment` v1.12.5@93af7d8 → v1.13.0@9516bf7

## [2.3.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.2.0...v2.3.0) - 2026-11-01

### 🚀 Features

- *(renovate)* Add grouping for GitHub Actions updates in Renovate config ([7c95ec2](https://github.com/DragonBishop/python-copier-template-ds/commit/7c95ec25af500c2c2049465484b37865a15f112e))

### 📦 Dependencies

- *(deps)* Update github actions ([22c2c44](https://github.com/DragonBishop/python-copier-template-ds/commit/22c2c4462810a2b7631f9e7f9b02d2f5f3643b0e))
  - `astral-sh/setup-uv` v7.6.0@37802ad → v10.3.2@07a047e
  - `actions/setup-python` v7.0.0@5fda3b9 → v7.1.0@6d4fd22
  - `semgrep/semgrep` 1.181.0 → 1.182.1
  - `MishaKav/pytest-coverage-comment` v1.12.3@9ee59af → v1.12.5@93af7d8
  - `pypa/gh-action-pypi-publish` v1.14.2@dc37677 → v1.14.3@7245906
- *(deps)* Update dependency ipykernel to v7 ([bb9d551](https://github.com/DragonBishop/python-copier-template-ds/commit/bb9d551253676bcf4ea9facf7e8c818c912fa794))
  - `ipykernel` 6.31.0 → 7.4.0
- *(deps)* Update template dependencies ([9cf9c4a](https://github.com/DragonBishop/python-copier-template-ds/commit/9cf9c4a23ec58b81730f2444667c9b91999b789a))
  - `astral-sh/ruff-pre-commit` v0.17.0 → v0.17.2
  - `rvben/rumdl-pre-commit` v0.2.79 → v0.3.0
  - `prek` 0.5.5 → 0.5.7
  - `ruff` 0.17.0 → 0.17.2
- *(deps)* Lock file maintenance ([fb21ad2](https://github.com/DragonBishop/python-copier-template-ds/commit/fb21ad274e70f83b54c53f06f758da7802538c6a))
  - `beartype` 0.22.9 → 0.23.1
  - `copier` 9.17.2 → 9.19.1
  - `dunamai` 1.26.2 → 1.26.3
  - `funcy` 2.0 → 2.1
  - `markupsafe` 3.0.3 → 3.0.4
  - `platformdirs` 4.11.5 → 4.13.5
  - `pydantic` 2.13.5 → 2.14.1
  - `pydantic-core` 2.46.5 → 2.50.1
  - `rumdl` 0.2.62 → 0.3.0
  - `wcwidth` 0.8.3 → 0.9.4

## [2.2.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.1.0...v2.2.0) - 2026-10-23

### 🚀 Features

- Link commit hashes and versions in git-cliff changelogs ([4df54be](https://github.com/DragonBishop/python-copier-template-ds/commit/4df54bef256f83054319a70b1e916e33e4a15f74))

### 📚 Documentation

- Copy the template from its full git URL ([7430a74](https://github.com/DragonBishop/python-copier-template-ds/commit/7430a74df4fa4b4ace6d02e13c19b9cd9482eb83))

### 📦 Dependencies

- *(deps)* Update template dependencies ([db0e8e5](https://github.com/DragonBishop/python-copier-template-ds/commit/db0e8e53c8295e5b1a38fa545a755a14debd04e2))
  - `astral-sh/ruff-pre-commit` v0.16.5 → v0.17.0
  - `rvben/rumdl-pre-commit` v0.2.62 → v0.2.79
  - `ipykernel` 6.29.5 → 6.31.0
  - `nbwipers` 0.7.1 → 0.7.2
  - `prek` 0.5.0 → 0.5.5
  - `ruff` 0.16.5 → 0.17.0
- *(deps)* Update actions/checkout action to v7 ([88de2d8](https://github.com/DragonBishop/python-copier-template-ds/commit/88de2d80e4333e9f1d1c6cdc510a693580e48953))
  - `actions/checkout` v6.1.0@d23441a → v7.0.1@3d3c42e
- *(deps)* Update actions/setup-python action to v7 ([d7019fe](https://github.com/DragonBishop/python-copier-template-ds/commit/d7019fe3159a65b07980a92ee0abd976c6f5b317))
  - `actions/setup-python` v6.3.0@ece7cb0 → v7.0.0@5fda3b9
- *(deps)* Update semgrep/semgrep docker tag to v1.181.0 ([0e1141a](https://github.com/DragonBishop/python-copier-template-ds/commit/0e1141a1071c52c6758b55fa22fe7bc7d12459ac))
  - `semgrep/semgrep` 1.180.0 → 1.181.0

### ⚙️ Miscellaneous Tasks

- Run workflows on main ([5bfaa3d](https://github.com/DragonBishop/python-copier-template-ds/commit/5bfaa3d3c98d75755e9d79454a13fcc8250d7bc5))

## [2.1.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v2.0.0...v2.1.0) - 2026-10-19

### 🚀 Features

- *(renovate)* Group minor and patch updates into one PR ([1266fb4](https://github.com/DragonBishop/python-copier-template-ds/commit/1266fb4417cab3b08544300ee35a6aaa2979a3e2))

### ⚙️ Miscellaneous Tasks

- Skip tests on release-only PRs ([55a23be](https://github.com/DragonBishop/python-copier-template-ds/commit/55a23be79daab4d328e25b34846e831dee278c33))

## [2.0.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.7.1...v2.0.0) - 2026-10-19

### 🚀 Features

- Add support for testing commit messages in cliff.toml ([3c41ef4](https://github.com/DragonBishop/python-copier-template-ds/commit/3c41ef4b4f3f3f38d00a564344e02898737746bf))
- Add renovate configuration for dependency management ([4d3357a](https://github.com/DragonBishop/python-copier-template-ds/commit/4d3357a333dacaadd916cd52c58c90d5e852b552))
- Add Renovate config as a tooling option ([02d6dda](https://github.com/DragonBishop/python-copier-template-ds/commit/02d6dda1d583a0a158e561fca73e6b165c28934a))
- [**breaking**] Replace project questions with structure and tooling multi-selects ([24f61bd](https://github.com/DragonBishop/python-copier-template-ds/commit/24f61bdb0953a13c1877e3390b93b92f76134b3b))
- Add Semgrep tooling option ([acffd48](https://github.com/DragonBishop/python-copier-template-ds/commit/acffd4879021dacb3dc56bb2ca39b94cccfe90de))
- Add 7-day dependency cooldown ([95e25fc](https://github.com/DragonBishop/python-copier-template-ds/commit/95e25fce512d3a20177315c97038b584b239eb7e))
- Lint PR commits instead of PR titles ([fd4af7c](https://github.com/DragonBishop/python-copier-template-ds/commit/fd4af7c54fde5cdde229ea887420dc725f10a60c))

### 🐛 Bug Fixes

- Add README.md to _skip_if_exists in copier.yml ([dfbe11f](https://github.com/DragonBishop/python-copier-template-ds/commit/dfbe11fa5d545c866868a7833fa7419c78fffe34))
- Write GitHub release notes with git-cliff ([e5dc2af](https://github.com/DragonBishop/python-copier-template-ds/commit/e5dc2af7e9f0c643935cf17b283630044c0ac73d))

### 📚 Documentation

- Consolidate commit and PR requirements into one section ([94a2ea9](https://github.com/DragonBishop/python-copier-template-ds/commit/94a2ea9210349c9524ecc9db52e70157a367730c))

### ♻️ Refactor

- [**breaking**] Always generate the module under src/ ([7b34c6d](https://github.com/DragonBishop/python-copier-template-ds/commit/7b34c6df3ab8622d110cfa936b878c246b057f5d))
- [**breaking**] Merge the README variants and gate notebooks/reports on structure ([73493ed](https://github.com/DragonBishop/python-copier-template-ds/commit/73493edfb1320ec55502fb32d46661f052a0e0ca))
- [**breaking**] Gate workflows and release files on tooling choices ([b97e968](https://github.com/DragonBishop/python-copier-template-ds/commit/b97e968d343dc3660b71b72a6b6ff5afeba5cd69))

### ⚙️ Miscellaneous Tasks

- Pin GitHub Actions to commit SHAs ([d6da400](https://github.com/DragonBishop/python-copier-template-ds/commit/d6da4007af6284510718d22f5442f3fd581dd276))
- Scan this repo with Semgrep ([ace3e13](https://github.com/DragonBishop/python-copier-template-ds/commit/ace3e1396a6716b6b5ba4327f0b316e8172059c3))

## [1.7.1](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.7.0...v1.7.1) - 2026-09-30

### 🐛 Bug Fixes

- Update justfile to initialize git with main branch and implement minot bug fixes on jinja templates ([a126abb](https://github.com/DragonBishop/python-copier-template-ds/commit/a126abb8747b7c36ca07ac7316e31ffa7b064717))

## [1.7.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.6.0...v1.7.0) - 2026-09-23

### 🚀 Features

- Update release workflow to conditionally regenerate CHANGELOG.md and adjust commit messages ([fdd734e](https://github.com/DragonBishop/python-copier-template-ds/commit/fdd734ebe6d2311be1ad5a9ca6b14995f326e60e))
- Update release workflow to use GitHub App client ID and upgrade token action version ([590d6d8](https://github.com/DragonBishop/python-copier-template-ds/commit/590d6d8c0a56d94e76cbf22dd7c08b879a70ad27))

## [1.6.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.5.0...v1.6.0) - 2026-09-20

### 🚀 Features

- *(release)* Authenticate release-please with GitHub App token ([f99692b](https://github.com/DragonBishop/python-copier-template-ds/commit/f99692b4f18bbdc55e3335b899793ddf785c8ebe))
- Enhance configuration for project setup and release management, edit README for clarity and readability. ([44d40b6](https://github.com/DragonBishop/python-copier-template-ds/commit/44d40b6a97cf171dc74c53ce1fe8bdd5b2c489a0))

### ⚙️ Miscellaneous Tasks

- *(release)* Update version to 1.5.0 in pyproject.toml and uv.lock; adjust release-please config ([fc8d9a9](https://github.com/DragonBishop/python-copier-template-ds/commit/fc8d9a9ced2af522663aa12f86621a0e4ba01fe2))

## [1.5.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.4.0...v1.5.0) - 2026-09-17

### 🚀 Features

- Add PyPI publishing support to the template ([578fb56](https://github.com/DragonBishop/python-copier-template-ds/commit/578fb56d8ae03830f2468cf0f6a93d4dc8ad7570))

### ⚙️ Miscellaneous Tasks

- Use dedicated PAT for release-please instead of repo Actions permission ([039857c](https://github.com/DragonBishop/python-copier-template-ds/commit/039857cb37e4bf55d46e27826f8e354c5dec7e49))
- *(template)* Use dedicated PAT for release-please ([cd823c3](https://github.com/DragonBishop/python-copier-template-ds/commit/cd823c3f85dc4d83349b188ba07fc62e2a3f4a23))

## [1.4.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.3.1...v1.4.0) - 2026-08-31

### 🚀 Features

- Add GitHub Actions workflows for linting, testing, and release management ([8227f4c](https://github.com/DragonBishop/python-copier-template-ds/commit/8227f4c607df6d576f77498af6f7c39bae86b28a))
- Update configuration for GitHub Actions and improve markdown linting setup ([4e48ebe](https://github.com/DragonBishop/python-copier-template-ds/commit/4e48ebe708b350cd260192b657d6202192cbcaee))
- Add CI for template repo itself, including release-please, git-cliff, and linting. Updated python dependencies for project and template. ([f88ed2c](https://github.com/DragonBishop/python-copier-template-ds/commit/f88ed2ca475d5abfdce5e0f09876e9fda0d68746))
- Enhance README with detailed template options and project structure descriptions ([a87c93e](https://github.com/DragonBishop/python-copier-template-ds/commit/a87c93eb49f96ff497c81912805b267e6c2dfa0b))
- Add GITHUB_TOKEN to release workflow and update rumdl exclusions ([88b21ba](https://github.com/DragonBishop/python-copier-template-ds/commit/88b21babdfb68b370c8abd9ba40c3608aa07d22a))

### 🐛 Bug Fixes

- *(template)* Lint fixes caught by the new CI ([f4601d0](https://github.com/DragonBishop/python-copier-template-ds/commit/f4601d095585a7349464bf24971f76e434d457be))

## [1.3.1](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.3.0...v1.3.1) - 2026-08-30

### 🚀 Features

- Make notebook tooling conditional on include_notebooks and update dependencies ([cde17cc](https://github.com/DragonBishop/python-copier-template-ds/commit/cde17cc0ef51a42d0c9973cc5bd56af01ec639c4))
- Make jupyter types_or conditional and allow multi-doc YAML in pre-commit ([43b1312](https://github.com/DragonBishop/python-copier-template-ds/commit/43b13127bafad4e2606c66a794f2829e4137d065))

## [1.3.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.2.1...v1.3.0) - 2026-08-24

### 🚀 Features

- Restore pre-commit and rumdl from upstream ([bfc9829](https://github.com/DragonBishop/python-copier-template-ds/commit/bfc982985275a26a28e06a7b6f6b7a84118a348b))

## [1.2.1](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.2.0...v1.2.1) - 2026-08-24

### 📚 Documentation

- Comment the copier-answers gitignore entry ([f54579d](https://github.com/DragonBishop/python-copier-template-ds/commit/f54579d2f6537c0c0cff32d8f6720d489b1595a3))

## [1.2.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.0.3...v1.2.0) - 2026-08-24

### 🚀 Features

- Make notebooks/ and reports/ optional, treat as one-time scaffolding ([25d61b4](https://github.com/DragonBishop/python-copier-template-ds/commit/25d61b4153396e97c9de65b81a83dea11a00d488))
- Treat src/ as one-time scaffolding too ([efaee23](https://github.com/DragonBishop/python-copier-template-ds/commit/efaee234c1d6f81256948198ccba46a1f470bdd7))
- Restore lint CI job and ruff dependency group from upstream ([158ecf2](https://github.com/DragonBishop/python-copier-template-ds/commit/158ecf23fec217111f8d83ea13b9aa2c35a840a7))

## [1.0.3](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.0.2...v1.0.3) - 2026-08-05

### 🐛 Bug Fixes

- Correct conditional syntax in install command and improve git initialization check ([97e3be9](https://github.com/DragonBishop/python-copier-template-ds/commit/97e3be97dfec813baaeb4f87497b8c24f6b9c778))

## [1.0.2](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.0.1...v1.0.2) - 2026-08-05

### 🐛 Bug Fixes

- Declare hatchling wheel packages explicitly ([adfce48](https://github.com/DragonBishop/python-copier-template-ds/commit/adfce482aef92bbbde3056e12c621f01f29df95c))

## [1.0.1](https://github.com/DragonBishop/python-copier-template-ds/compare/v1.0.0...v1.0.1) - 2026-08-02

### 🐛 Bug Fixes

- Corrections to issue forms missed in v1.0.0 ([a0e7b0e](https://github.com/DragonBishop/python-copier-template-ds/commit/a0e7b0ec8bed0a4dab295d6c3c4826910cd8da5b))

## [1.0.0](https://github.com/DragonBishop/python-copier-template-ds/compare/v0.1.1...v1.0.0) - 2026-08-02

### 🚀 Features

- [**breaking**] Replace markdown issue templates with issue forms ([554d2c9](https://github.com/DragonBishop/python-copier-template-ds/commit/554d2c954dbb8b10a17b9d28c6fa990d0bd10b51))

## [0.1.1](https://github.com/DragonBishop/python-copier-template-ds/compare/v0.1.3...v0.1.1) - 2026-08-01

### 🚀 Features

- Add project type and module inclusion options to copier template; implement CI workflow and update README structure ([8c9c3fd](https://github.com/DragonBishop/python-copier-template-ds/commit/8c9c3fd26a72d6b080477eb8379d5d96fd46e994))

### ⚙️ Miscellaneous Tasks

- Add GitHub issue templates for bug reports, documentation updates, feature proposals, and technical debt resolution ([c4f993b](https://github.com/DragonBishop/python-copier-template-ds/commit/c4f993b8569ec899b99d41dc1c731251f374d976))
- Moved issue templates for bug reports, documentation updates, feature proposals, and technical debt resolution ([80004a7](https://github.com/DragonBishop/python-copier-template-ds/commit/80004a7071bb3c7d7784bfdf1e00004fca85a15b))
- Update issue templates for consistency and clarity ([48e1fc4](https://github.com/DragonBishop/python-copier-template-ds/commit/48e1fc4cb89f83f8f820641500f6ba09f702aded))
- Update README and issue templates for consistency and clarity ([3bfde9c](https://github.com/DragonBishop/python-copier-template-ds/commit/3bfde9c8be172d4bebbf5fc0add675977dd973f8))

### Refactor

- Remove pre-commit/Ruff, update README and template structure ([0e9973f](https://github.com/DragonBishop/python-copier-template-ds/commit/0e9973f521c93d046e81b341bdbd42bac9cd5ad9))

## [0.1.2](https://github.com/DragonBishop/python-copier-template-ds/releases/tag/v0.1.2) - 2026-03-17

