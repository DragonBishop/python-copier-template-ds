import json
import shutil

import pytest
import yaml

COLLECTION = "ansible/ansible_collections/example/deploy"


def release_config(project):
    return json.loads((project / ".github/release-please-config.json").read_text())


def test_python_release_updates_package_version(render):
    project = render(tooling=["github_actions", "releases"])
    config = release_config(project)
    assert config["release-type"] == "python"
    assert "src/test_project/__init__.py" in config["extra-files"]


def test_standalone_release_requires_no_python_project(render):
    project = render("ci-cd/github-actions", workflows=["releases"])
    assert release_config(project)["release-type"] == "simple"
    assert not (project / "pyproject.toml").exists()


@pytest.fixture(params=["standalone", "python"])
def project(request, render):
    if request.param == "python":
        return render(tooling=["github_actions", "releases"])
    return render("ci-cd/github-actions", workflows=["releases"])


def add_collection(project, render):
    render(
        "infrastructure/ansible",
        dest=project,
        ansible_namespace="example",
        ansible_collection="deploy",
    )


def test_release_rule_targets_collection_version(project, render):
    add_collection(project, render)
    files = release_config(project)["extra-files"]
    rule = next(entry for entry in files if isinstance(entry, dict))
    assert rule["type"] == "yaml"
    assert rule["glob"]
    assert rule["jsonpath"] == "$.version"
    assert list(project.glob(rule["path"])) == [project / COLLECTION / "galaxy.yml"]


def commit(project, run, message):
    run(project, "git", "add", "-A")
    run(project, "git", "commit", "-qm", message)


@pytest.fixture
def release_pr(project, render, run):
    run(project, "git", "init", "-q", "-b", "main")
    run(project, "git", "config", "user.name", "test")
    run(project, "git", "config", "user.email", "test@example.invalid")
    commit(project, run, "chore: initialize repository")
    run(project, "git", "tag", "v0.1.0")

    add_collection(project, render)
    commit(project, run, "feat: add deployment role")
    (project / "notes.txt").write_text("unrelated")
    commit(project, run, "fix: adjust unrelated notes")

    manifest = project / ".github/.release-please-manifest.json"
    manifest.write_text('{".": "0.2.0"}')
    galaxy = project / COLLECTION / "galaxy.yml"
    galaxy.write_text(galaxy.read_text().replace("version: 0.1.0", "version: 0.2.0"))
    commit(project, run, "chore(main): release 0.2.0")
    return project


def generate_changelog(project, run, tmp_path):
    binary = tmp_path / "git-cliff/bin/git-cliff"
    binary.parent.mkdir(parents=True)
    binary.symlink_to(shutil.which("git-cliff"))
    workflow = yaml.safe_load((project / ".github/workflows/release.yml").read_text())
    steps = workflow["jobs"]["release-please"]["steps"]
    step = next(s for s in steps if s.get("name") == "Generate collection changelogs")
    run(
        project,
        "env",
        f"RUNNER_TEMP={tmp_path}",
        "TAG=v0.2.0",
        "GITHUB_REPOSITORY=example/demo",
        "bash",
        "-e",
        "-c",
        step["run"],
    )


def test_release_stages_only_collection_changes(release_pr, run, tmp_path):
    generate_changelog(release_pr, run, tmp_path)
    changelog = release_pr / COLLECTION / "CHANGELOG.md"
    contents = changelog.read_text()
    assert "0.2.0" in contents
    assert "Add deployment role" in contents
    assert "unrelated" not in contents
    staged = run(release_pr, "git", "diff", "--cached", "--name-only")
    assert staged.stdout.splitlines() == [f"{COLLECTION}/CHANGELOG.md"]
