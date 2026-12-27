import json
import tomllib
from itertools import product
from pathlib import Path

import pytest
import yaml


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


def test_variant(variant):
    answers = yaml.safe_load((variant / ".copier-answers.yml").read_text())
    assert {"infrastructure", "ansible_namespace", "ansible_collection"}.isdisjoint(
        answers
    )
    for path in ("ansible", "ansible.cfg", "infra"):
        assert not (variant / path).exists()
    assert (variant / "LICENSE").read_text().startswith("MIT License")
    assert "## License" not in (variant / "README.md").read_text()
    runners = answers["task_runner"]
    tooling = answers["tooling"]
    assert not list(variant.rglob("check.sh"))
    for runner, file in [("just", "justfile"), ("mise", "mise.toml")]:
        path = variant / file
        assert path.is_file() == (runner in runners)

    hooks = (variant / ".pre-commit-config.yaml").read_text()
    assert "ruff-check" in hooks and "pytest" not in hooks
    assert ("rumdl" in hooks) == ("rumdl" in tooling)
    workflows = variant / ".github/workflows"
    lint, tests = workflows / "lint.yml", workflows / "tests.yml"
    assert lint.is_file() == tests.is_file() == ("github_actions" in tooling)
    if "github_actions" in tooling:
        lint_commands = lint.read_text()
        test_commands = tests.read_text()
        assert "ruff check" in lint_commands and "pytest" not in lint_commands
        assert ("rumdl" in lint_commands) == ("rumdl" in tooling)
        assert "pytest" in test_commands and "ruff" not in test_commands
        assert "prek" not in lint_commands + test_commands
    for script in (variant / "tests/bats").glob("*.bats"):
        assert "prek" not in script.read_text()
    if "renovate" in tooling:
        assert (
            json.loads((variant / ".github/renovate.json").read_text())["copier"][
                "enabled"
            ]
            is False
        )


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


def test_markdown_exclusions(render, run):
    project = render(structure=["reports"], tooling=["rumdl"])
    for path in ("license.md", "reports/REPORT.md"):
        (project / path).write_text("Plain text\n")
    run(project, "rumdl", "check", ".")
    run(project, "rumdl", "check", "reports/REPORT.md")
    (project / "reports/cleaning-log.md").write_text("Plain text\n")
    result = run(project, "rumdl", "check", ".", check=False)
    assert result.returncode and "cleaning-log.md" in result.stdout
