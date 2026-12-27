from pathlib import Path

import pytest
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
OPTIONS = {
    "tooling": {"task_runner": ["just", "mise"]},
    "ci-cd/github-actions": {"workflows": ["infrastructure", "tekton"]},
}


def snapshot(project):
    return {
        p.relative_to(project).as_posix(): p.read_bytes()
        for p in project.rglob("*")
        if p.is_file()
    }


def answers_file(component):
    return f".copier-{Path(component).name}.yml"


def compose(render, dest, components):
    (dest / ".github/workflows").mkdir(parents=True)
    for name in OWNED:
        (dest / name).write_text("project-owned")
    for component in components:
        render(component, dest=dest, **OPTIONS.get(component, {}))
    return dest


@pytest.fixture
def combined(render, tmp_path):
    return compose(render, tmp_path / "forward", COMPONENTS)


def test_component_order_does_not_change_output(combined, render, tmp_path):
    reverse = compose(render, tmp_path / "reverse", reversed(COMPONENTS))
    assert snapshot(reverse) == snapshot(combined)


def test_each_template_records_its_source(combined, source):
    for component in COMPONENTS:
        answers = yaml.safe_load((combined / answers_file(component)).read_text())
        assert answers["_src_path"] == str(source / "templates" / component)


def test_composition_preserves_existing_files(combined):
    for name in OWNED:
        assert (combined / name).read_text() == "project-owned"


def test_composed_layout(combined):
    for name in OUTPUTS:
        assert (combined / name).read_bytes()
    roots = {Path(name).parts[0] for name in (*OWNED, *OUTPUTS)}
    answers = {answers_file(component) for component in COMPONENTS}
    assert {p.name for p in combined.iterdir()} == roots | answers
    readme = combined / "ansible/ansible_collections/local/project/README.md"
    assert "(playbooks/site.yml)" in readme.read_text()


def test_composition_adds_no_check_wrappers(combined):
    assert not list(combined.rglob("check.sh"))
    assert "[tasks." not in (combined / "mise.toml").read_text()
    assert "check:" not in (combined / "justfile").read_text()


def test_recopy_preview_leaves_project_unchanged(combined, monkeypatch):
    before = snapshot(combined)
    monkeypatch.chdir(combined)
    for component in COMPONENTS:
        run_recopy(
            combined,
            answers_file=answers_file(component),
            defaults=True,
            pretend=True,
            quiet=True,
        )
    assert snapshot(combined) == before


def test_existing_containerfile(render, tmp_path):
    path = tmp_path / "Containerfile"
    path.write_text("FROM scratch")
    render("ci-cd/containers", dest=tmp_path)
    assert path.read_text() == "FROM scratch"


@pytest.mark.parametrize(
    "component, name, other",
    [
        ("infrastructure/ansible", "infrastructure", "tekton"),
        ("ci-cd/tekton", "tekton", "ansible"),
    ],
)
def test_independent_workflows(render, component, name, other):
    project = render(component)
    assert not (project / other).exists()
    render("ci-cd/github-actions", dest=project, workflows=[name])
    [workflow] = (project / ".github/workflows").iterdir()
    assert workflow.name == f"{name}.yml"
    assert other not in workflow.read_text().lower()
    config = yaml.load(workflow.read_text(), Loader=yaml.BaseLoader)
    paths = config["on"]["pull_request"]["paths"]
    assert any(pattern.startswith(f"{Path(component).name}/") for pattern in paths)


@pytest.mark.parametrize(
    "component, name",
    [
        (
            "infrastructure/ansible",
            "ansible/ansible_collections/local/project/playbooks/site.yml",
        ),
        ("infrastructure/opentofu", "infra/example/plan/main.tf"),
        ("ci-cd/tekton", "tekton/pipelines/check-source.yaml"),
        ("ci-cd/containers", "Containerfile"),
    ],
)
def test_recopy_preserves_starter_files(render, component, name):
    project = render(component)
    path = project / name
    path.write_text("local edits")
    run_recopy(
        project,
        answers_file=answers_file(component),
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
