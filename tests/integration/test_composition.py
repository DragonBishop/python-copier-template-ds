from pathlib import Path

import yaml
from copier import run_recopy

COMPONENTS = (
    "tooling",
    "infrastructure/ansible",
    "infrastructure/opentofu",
    "ci-cd/github-actions",
    "ci-cd/tekton",
    "ci-cd/containers",
)
OWNED = (
    "README.md",
    ".gitignore",
    "pyproject.toml",
    "uv.lock",
    "ansible.cfg",
    ".github/workflows/tests.yml",
)
OUTPUTS = (
    "mise.toml",
    "mise.lock",
    "justfile",
    "Containerfile",
    "ansible/ansible_collections/local/project/playbooks/site.yml",
    "infra/example/plan/main.tf",
    "tekton/tasks/check-file.yaml",
    "tekton/pipelines/check-source.yaml",
    ".github/workflows/infrastructure.yml",
    ".github/workflows/tekton.yml",
)


def snapshot(project):
    return {
        p.relative_to(project).as_posix(): p.read_bytes()
        for p in project.rglob("*")
        if p.is_file()
    }


def test_composition(render, source, tmp_path, monkeypatch):
    for order, components in [
        ("forward", COMPONENTS),
        ("reverse", reversed(COMPONENTS)),
    ]:
        dest = tmp_path / order
        (dest / ".github/workflows").mkdir(parents=True)
        for name in OWNED:
            (dest / name).write_text("project-owned")
        for component in components:
            data = {
                "tooling": {"task_runner": ["just", "mise"]},
                "ci-cd/github-actions": {"workflows": ["infrastructure", "tekton"]},
            }.get(component, {})
            render(component, dest=dest, **data)
            answers = dest / f".copier-{Path(component).name}.yml"
            assert yaml.safe_load(answers.read_text())["_src_path"] == str(
                source / "templates" / component
            )
        files = snapshot(dest)
        assert all(files[name] == b"project-owned" for name in OWNED)
        assert all(files[name] for name in OUTPUTS)
        assert (
            b"(playbooks/site.yml)"
            in files["ansible/ansible_collections/local/project/README.md"]
        )
        assert not list(dest.rglob("check.sh"))
        assert "[tasks." not in (dest / "mise.toml").read_text()
        assert "check:" not in (dest / "justfile").read_text()
        assert {p.name for p in dest.iterdir()} == {
            *(Path(name).parts[0] for name in (*OWNED, *OUTPUTS)),
            *(f".copier-{Path(component).name}.yml" for component in COMPONENTS),
        }

    project = tmp_path / "forward"
    monkeypatch.chdir(project)
    for answers in project.glob(".copier-*.yml"):
        run_recopy(
            project, answers_file=answers.name, defaults=True, pretend=True, quiet=True
        )
    assert snapshot(project) == snapshot(tmp_path / "reverse")


def test_existing_containerfile(render, tmp_path):
    path = tmp_path / "Containerfile"
    path.write_text("FROM scratch")
    render("ci-cd/containers", dest=tmp_path)
    assert path.read_text() == "FROM scratch"


def test_independent_workflows(render, tmp_path):
    for component, name, other in [
        ("infrastructure/ansible", "infrastructure", "tekton"),
        ("ci-cd/tekton", "tekton", "ansible"),
    ]:
        project = render(component, dest=tmp_path / name)
        assert not (project / other).exists()
        render("ci-cd/github-actions", dest=project, workflows=[name])
        [workflow] = (project / ".github/workflows").iterdir()
        assert workflow.name == f"{name}.yml"
        assert other not in workflow.read_text().lower()
        config = yaml.load(workflow.read_text(), Loader=yaml.BaseLoader)
        paths = config["on"]["pull_request"]["paths"]
        assert any(pattern.startswith(f"{Path(component).name}/") for pattern in paths)


def test_recopy_preserves_starter_files(render, tmp_path):
    for component, name in [
        (
            "infrastructure/ansible",
            "ansible/ansible_collections/local/project/playbooks/site.yml",
        ),
        ("infrastructure/opentofu", "infra/example/plan/main.tf"),
        ("ci-cd/tekton", "tekton/pipelines/check-source.yaml"),
        ("ci-cd/containers", "Containerfile"),
    ]:
        project = render(component, dest=tmp_path / Path(component).name)
        path = project / name
        path.write_text("local edits")
        run_recopy(
            project,
            answers_file=f".copier-{Path(component).name}.yml",
            defaults=True,
            overwrite=True,
            quiet=True,
        )
        assert path.read_text() == "local edits"


def test_standalone_releases_preserve_python_release_files(render):
    project = render(tooling=["github_actions", "releases"])
    before = snapshot(project / ".github")
    render(
        "ci-cd/github-actions", dest=project, workflows=["infrastructure", "releases"]
    )
    after = snapshot(project / ".github")
    assert after.pop("workflows/infrastructure.yml")
    assert after == before
