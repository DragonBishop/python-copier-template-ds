import shutil
import tomllib
from pathlib import Path

import pytest
from copier import run_copy, run_update

STRUCTURE = ["data", "visualization", "features", "models", "notebooks", "reports"]
TOOLING = [
    "github_actions",
    "releases",
    "rumdl",
    "renovate",
    "semgrep",
    "pypi",
    "image",
    "bats",
]


def commit(run, repo):
    run(repo, "git", "add", "-A")
    run(
        repo,
        "git",
        "-c",
        "user.name=test",
        "-c",
        "user.email=test@example.invalid",
        "commit",
        "--allow-empty",
        "-qm",
        "fixture",
    )


@pytest.fixture
def template_repo(source, tmp_path, run):
    root = Path(__file__).resolve().parents[2]
    repo = tmp_path / "repo"
    run(tmp_path, "git", "clone", "--quiet", "--no-checkout", root, repo)
    shutil.copytree(source, repo, dirs_exist_ok=True)
    commit(run, repo)
    return repo


@pytest.fixture
def released_project(template_repo, tmp_path, run):
    tag = run(template_repo, "git", "describe", "--tags", "--abbrev=0").stdout.strip()
    project = tmp_path / "project"
    data = {"project_name": "Update Test", "tooling": TOOLING, "structure": STRUCTURE}
    run_copy(
        str(template_repo),
        project,
        data=data,
        vcs_ref=tag,
        defaults=True,
        unsafe=True,
        quiet=True,
        skip_tasks=True,
    )
    run(project, "git", "init", "-q", "-b", "main")
    commit(run, project)
    return project


def update(project, run, *, skip_if_exists=(), **data):
    run_update(
        project,
        skip_if_exists=skip_if_exists,
        data=data,
        vcs_ref="HEAD",
        defaults=True,
        overwrite=True,
        unsafe=True,
        quiet=True,
        skip_tasks=True,
        conflict="inline",
    )
    assert not run(project, "git", "ls-files", "-u").stdout
    assert not list(project.rglob("*.rej"))


@pytest.fixture(params=["direct", "staged"])
def upgraded_project(released_project, run, request):
    project = released_project
    with (project / "pyproject.toml").open("a") as file:
        file.write("\n[tool.local]\nkeep = true\n")
    (project / "README.md").write_text("Local documentation")
    commit(run, project)
    if request.param == "staged":
        update(project, run)
        commit(run, project)
    update(
        project,
        run,
        task_runner=["just", "mise"],
        tooling=[*TOOLING, "cluster"],
    )
    return project


def test_upgrade_preserves_edits(upgraded_project):
    config = tomllib.loads((upgraded_project / "pyproject.toml").read_text())
    assert config["tool"]["local"]["keep"]
    assert (upgraded_project / "README.md").read_text() == "Local documentation"


def test_upgrade_adds_cluster_tasks(upgraded_project, run):
    config = tomllib.loads((upgraded_project / "mise.toml").read_text())
    assert {"cluster-check", "publish-flow", "publish-ml"} <= config["tasks"].keys()
    run(upgraded_project, "mise", "lock", "--check")


def test_repeated_upgrade_is_clean(upgraded_project, run):
    commit(run, upgraded_project)
    update(upgraded_project, run)
    assert not run(upgraded_project, "git", "status", "--porcelain").stdout


@pytest.mark.parametrize(
    ("component", "path"),
    [
        ("ansible", "ansible/ansible_collections/local/project/galaxy.yml"),
        ("opentofu", "infra/example/plan/main.tf"),
    ],
)
def test_upgrade_preserves_standalone_template(
    released_project, render, run, component, path
):
    project = released_project
    render(f"infrastructure/{component}", dest=project)
    answers = project / f".copier-{component}.yml"
    files = [project / path, answers]
    before = [file.read_bytes() for file in files]
    commit(run, project)
    update(project, run)
    assert [file.read_bytes() for file in files] == before


def test_project_owned_files(released_project, run):
    project = released_project
    paths = [
        "README.md",
        "data/.gitignore",
        "reports/REPORT.md",
        "src/update_test/__init__.py",
        "tests/test_example.py",
    ]
    for name in paths:
        (project / name).write_text("project content\n")
    shutil.rmtree(project / "notebooks")
    commit(run, project)
    update(project, run)
    for name in paths:
        assert (project / name).read_text() == "project content\n"
    assert not (project / "notebooks").exists()


def test_custom_workflows(released_project, run):
    project = released_project
    workflows = [".github/workflows/lint.yml", ".github/workflows/tests.yml"]
    for name in workflows:
        (project / name).write_text("name: Custom workflow\n")
    commit(run, project)
    update(project, run, skip_if_exists=workflows, task_runner=["just", "mise"])
    assert (project / "mise.toml").is_file()
    for name in workflows:
        assert (project / name).read_text() == "name: Custom workflow\n"
