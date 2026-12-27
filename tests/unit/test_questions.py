import pytest
import yaml
from jinja2 import Environment, StrictUndefined


@pytest.fixture
def question(source):
    def load(path, key):
        text = (source / "templates" / path).read_text()
        return next(yaml.safe_load_all(text))[key]

    return load


def validate(question, **answers):
    template = Environment(
        undefined=StrictUndefined,
        extensions=["jinja2_ansible_filters.AnsibleCoreFiltersExtension"],
    ).from_string(question["validator"])
    return template.render(**answers).strip()


def test_runner_default(question):
    runner = question("tooling/runners.yml", "task_runner")
    assert runner["default"] == ["just"]
    assert validate(runner, task_runner=[]) == "Choose at least one."
    assert not validate(runner, task_runner=runner["default"])


@pytest.mark.parametrize(
    "component, key, default",
    [
        ("ansible", "ansible_namespace", "local"),
        ("ansible", "ansible_collection", "project"),
        ("opentofu", "module_name", "example"),
    ],
)
def test_standalone_defaults(question, component, key, default):
    field = question(f"infrastructure/{component}/copier.yml", key)
    assert field["default"] == default
    assert not validate(field, **{key: default})
