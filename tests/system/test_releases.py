import json
import shutil

import pytest
import yaml


@pytest.mark.parametrize("python", [False, True], ids=["standalone", "python"])
def test_collection_release(render, run, tmp_path, python):
    if python:
        project = render(tooling=["github_actions", "releases"])
    else:
        project = render("ci-cd/github-actions", workflows=["releases"])
    github = project / ".github"
    config = json.loads((github / "release-please-config.json").read_text())
    assert config["release-type"] == ("python" if python else "simple")
    if python:
        assert "src/test_project/__init__.py" in config["extra-files"]
    else:
        assert not (project / "pyproject.toml").exists()
    workflow = yaml.safe_load((github / "workflows/release.yml").read_text())
    steps = workflow["jobs"]["release-please"]["steps"]
    scripts = {
        step["name"]: step["run"] for step in steps if "run" in step and "name" in step
    }
    run(project, "git", "init", "-q", "-b", "main")
    run(project, "git", "config", "user.name", "test")
    run(project, "git", "config", "user.email", "test@example.invalid")

    def commit(message):
        run(project, "git", "add", "-A")
        run(project, "git", "commit", "-qm", message)

    commit("chore: initialize repository")
    run(project, "git", "tag", "v0.1.0")
    render(
        "infrastructure/ansible",
        dest=project,
        ansible_namespace="example",
        ansible_collection="deploy",
    )
    commit("feat: add deployment role")
    (project / "notes.txt").write_text("unrelated")
    commit("fix: adjust unrelated notes")
    rule = next(f for f in config["extra-files"] if isinstance(f, dict))
    assert rule["type"] == "yaml" and rule["glob"] and rule["jsonpath"] == "$.version"
    [galaxy] = project.glob(rule["path"])
    assert (
        galaxy.relative_to(project).as_posix()
        == "ansible/ansible_collections/example/deploy/galaxy.yml"
    )
    (github / ".release-please-manifest.json").write_text('{".": "0.2.0"}')
    galaxy.write_text(galaxy.read_text().replace("version: 0.1.0", "version: 0.2.0"))
    commit("chore(main): release 0.2.0")

    binary = tmp_path / "git-cliff/bin/git-cliff"
    binary.parent.mkdir(parents=True)
    binary.symlink_to(shutil.which("git-cliff"))
    run(
        project,
        "env",
        f"RUNNER_TEMP={tmp_path}",
        "TAG=v0.2.0",
        "GITHUB_REPOSITORY=example/demo",
        "bash",
        "-e",
        "-c",
        scripts["Generate collection changelogs"],
    )
    changelog = galaxy.with_name("CHANGELOG.md")
    contents = changelog.read_text()
    assert "0.2.0" in contents and "Add deployment role" in contents
    assert "unrelated" not in contents
    assert run(project, "git", "diff", "--cached", "--name-only").stdout.strip() == str(
        changelog.relative_to(project)
    )
