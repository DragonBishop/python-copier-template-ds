import json
import tomllib
from itertools import product
from pathlib import Path

import pytest


@pytest.mark.parametrize(
    ("answers", "message"),
    [
        ({"project_name": "two  spaces"}, "single spaces"),
        ({"task_runner": []}, "Choose at least one"),
        ({"tooling": ["cluster"]}, "cluster needs mise"),
        ({"tooling": ["image"]}, "image needs releases"),
        ({"tooling": ["releases"]}, "releases needs github_actions"),
    ],
)
def test_invalid_answers(render, answers, message):
    with pytest.raises(ValueError, match=message):
        render(**answers)


@pytest.mark.parametrize("name", ["my project", "my Project", "My PROJECT"])
def test_project_name_preserves_case(render, name):
    project = render(project_name=name)
    assert (project / "README.md").read_text().splitlines()[0] == f"# {name}"
    assert (project / "src/my_project/__init__.py").is_file()


@pytest.mark.parametrize(
    ("component", "answers", "message"),
    [
        ("ansible", {"ansible_namespace": "x"}, "at least two"),
        ("ansible", {"ansible_collection": "../bad"}, "Use lowercase"),
        ("opentofu", {"module_name": "../bad"}, "snake_case"),
    ],
)
def test_invalid_infrastructure_names(render, component, answers, message):
    with pytest.raises(ValueError, match=message):
        render(f"infrastructure/{component}", **answers)


def test_saved_answers(answers, expected_answers):
    for key, value in expected_answers.items():
        if isinstance(value, list):
            assert set(answers[key]) == set(value)
        else:
            assert answers[key] == value


def test_python_project_excludes_infrastructure(variant, answers):
    assert {"infrastructure", "ansible_namespace", "ansible_collection"}.isdisjoint(
        answers
    )
    for path in ("ansible", "ansible.cfg", "infra"):
        assert not (variant / path).exists()


def test_runner_files(variant, answers):
    runners = answers["task_runner"]
    assert (variant / "justfile").is_file() == ("just" in runners)
    assert (variant / "mise.toml").is_file() == ("mise" in runners)
    assert not list(variant.rglob("check.sh"))


def test_workflow_selection(variant, answers):
    workflow = variant / ".github/workflows/tests.yml"
    assert workflow.is_file() == ("github_actions" in answers["tooling"])


def test_project_renovate(variant, answers):
    config = variant / ".github/renovate.json"
    assert config.is_file() == ("renovate" in answers["tooling"])
    if config.exists():
        assert json.loads(config.read_text())["copier"]["enabled"] is False


def test_repository_renovate():
    config = Path(__file__).resolve().parents[2] / ".github/renovate.json"
    assert json.loads(config.read_text())["copier"]["enabled"] is False


@pytest.mark.parametrize(
    ("just", "bats", "rumdl"), list(product([False, True], repeat=3))
)
def test_tool_locks(render, run, just, bats, rumdl):
    project = render(
        task_runner=["just", "mise"] if just else ["mise"],
        tooling=[
            name for name, enabled in [("bats", bats), ("rumdl", rumdl)] if enabled
        ],
    )
    pins = tomllib.loads((project / "mise.toml").read_text())["tools"]
    locked = tomllib.loads((project / "mise.lock").read_text())["tools"]
    assert pins.keys() == locked.keys()
    run(project, "mise", "lock", "--check")
